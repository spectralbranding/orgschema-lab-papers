"""How often a weekly figure is called better when nothing changed: three readings side by side.

The sign of two averages, an individuals control chart read as a verdict, and the two-line rule
(two_line_rule.py), on simulated series and on two public sets. Also whether the size the rule's
planning function gives is found as often as it says.

    python3 -I study.py DATA OUT_DIR        (DATA = the folder fetch.sh filled; about three minutes)

Writes OUT_DIR/rates.csv (every case, with intervals) and OUT_DIR/plan_found.csv. Standard library
only. Seeds are fixed in the code. Companion code of Zharnikov (2026br); MIT licence.

Written into this program before its first run (2026-12-28), not registered publicly
- Limit: a rule is acceptable when, with nothing changed, it claims a change in either direction in at
  most 10% of cases from a random start, and "better" in at most 10% after the worst month.
- New York types read: at least one request in every one of the 104 weeks, 10 a week on average, and
  5% to 95% of all requests closed within 7 days. Products read: at least one item a week on average.
- Chart: the average of the weeks before, limits at 2.66 times their mean moving range (NIST handbook
  6.3.2.2). It says better when a week after gives a signal on the better side, and worse likewise;
  both can happen. `chart, limits`: one week beyond a limit. `chart, limits and run`: also 8 weeks in
  a row on one side of the average. `chart, all four`: also 2 of 3 weeks beyond two thirds of the
  distance to a limit and 4 of 5 beyond one third (Western Electric).
- After the worst month: the start follows the worst average of 4 weeks among up to 52 possible
  starts. The two-line rule is then told of the bad spell and leaves 4 weeks out; the chart is read
  with those weeks and without them.
- The simulated change is a steady step in the ordinary spread of the series (real sets: the spread
  around a straight line through the window). Lower is better throughout; the real sets are read both
  ways round and averaged.

The rows added on 2026-12-29 are in added.py; they reuse the windows built here and change no row of
this program.
"""

import csv
import glob
import json
import sys
from collections import defaultdict
from datetime import date
from math import exp, fsum
from pathlib import Path
from random import Random
from statistics import fmean as mean, stdev

sys.path.insert(0, str(Path(__file__).resolve().parent))
import two_line_rule as ws  # noqa: E402

PAR = json.loads((Path(__file__).resolve().parent / "parameters.json").read_text())
N, STARTS, WORST = 2000, 10, 4
CORRELATIONS = (0, 0.2, 0.5, 0.8)
RANDOM_WEEKS, WORST_WEEKS = ((26, 12), (12, 8)), ((26, 12), (16, 8))
TWO_LINE = "two-line rule"
CITY, SALES = "New York requests, share closed in 7 days", "Sales, items a week"


def simulated(n, carried, rng, make=lambda v: v):
    y, fresh = [rng.gauss(0, 1)], (1 - carried**2) ** 0.5
    while len(y) < n:
        y.append(carried * y[-1] + fresh * rng.gauss(0, 1))
    return [make(v) for v in y]


def sign(before, after, spell):
    d = mean(after) - mean(before)
    return d < 0, d > 0, True


def month(before, after, spell):
    return sign(before[-4:], after[:4], spell)


def two_line(before, after, spell):
    r = ws.read(before, after, False, spell, 10**6, PAR)
    return r["reading"] == "better", r["reading"] == "worse", "why" not in r


def chart(run, zones, drop=False):
    def rule(before, after, spell):
        base = before[:-4] if drop else before
        m = mean(base)
        third = 2.66 / 3 * mean(abs(p - q) for p, q in zip(base, base[1:]))

        def signal(z):
            if any(v > 3 * third for v in z):
                return True
            if run and any(all(v > 0 for v in z[i : i + 8]) for i in range(len(z) - 7)):
                return True
            return zones and (
                any(
                    sum(v > 2 * third for v in z[i : i + 3]) >= 2
                    for i in range(len(z) - 2)
                )
                or any(
                    sum(v > third for v in z[i : i + 5]) >= 4 for i in range(len(z) - 4)
                )
            )

        return (
            bool(signal([m - v for v in after])),
            bool(signal([v - m for v in after])),
            True,
        )

    return rule


RULES = {
    "4 weeks against 4, sign": month,
    "all weeks, sign": sign,
    TWO_LINE: two_line,
    "chart, limits": chart(False, False),
    "chart, limits and run": chart(True, False),
    "chart, all four": chart(True, True),
}
LESS = {
    "chart, limits, month left out": chart(False, False, True),
    "chart, limits and run, month left out": chart(True, False, True),
    "chart, all four, month left out": chart(True, True, True),
}
HEADER = (
    "data,case,weeks,start,change,rule,series,better,better_lo,better_hi,"
    "worse,worse_lo,worse_hi,either,either_lo,either_hi,read"
).split(",")


def wilson(p, n):
    """The 95% Wilson score interval (low, high) for a share p observed on n series."""
    z = 1.96
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5 / (1 + z * z / n)
    return max(0.0, centre - half), min(1.0, centre + half)


def rates(per, rng):
    """per: one [better, worse, either, read] list of rates per series. Returns four (rate, low, high)."""
    out = []
    for k in range(4):
        v = [p[k] for p in per]
        if len(v) >= 1000:  # simulated series: one window each
            out.append((mean(v), *wilson(mean(v), len(v))))
        else:
            b = sorted(mean(rng.choices(v, k=len(v))) for _ in range(500))
            out.append((mean(v), b[12], b[487]))
    return out


def record(rows, data, case, before, after, start, change, windows):
    """windows: {series: [(before, after)]}; rates are averaged within a series, then over series; the interval
    resamples whole series."""
    rng = Random(7)
    for name, rule in (RULES | LESS if start == "worst month" else RULES).items():
        per = []
        for w in windows.values():
            got = [rule(b, a, start == "worst month") for b, a in w]
            per.append(
                [
                    mean(f(g) for g in got)
                    for f in (
                        lambda g: g[0],
                        lambda g: g[1],
                        lambda g: g[0] or g[1],
                        lambda g: g[2],
                    )
                ]
            )
        out = rates(per, rng)
        rows.append(
            [
                data,
                case,
                f"{before}+{after}",
                start,
                change,
                name,
                len(per),
                *[round(100 * x, 1) for o in out[:3] for x in o],
                round(100 * out[3][0], 1),
            ]
        )


def worst_start(y, before, after, rng):
    """The stretch of y read, and the start in it that follows the worst 4 weeks among the possible starts."""
    long = min(len(y), before + 51 + after)
    o = rng.randrange(len(y) - long + 1)
    y = y[o : o + long]
    # Exactly rounded totals, and the earliest start where two are equal (max returns the first), so
    # that the start does not depend on how an interpreter rounds a running sum.
    s = max(range(before, len(y) - after + 1), key=lambda t: fsum(y[t - WORST : t]))
    return y, s


def after_worst(y, before, after, rng):
    y, s = worst_start(y, before, after, rng)
    return y[s - before : s], y[s : s + after]


def spread(y):
    c, m, b = (len(y) - 1) / 2, mean(y), ws.trend(y)
    return stdev(v - m - b * (i - c) for i, v in enumerate(y))


def city_counts(data):
    """{request type: ([requests per week], [closed within 7 days per week])} for the 104 weeks from 2023-01-02.

    Read from DATA/nyc_weekly.csv where it exists (the fixed extract shipped with the paper, written by
    extract.py); otherwise added up from the daily files fetch.sh downloads. The two give the same counts.
    """
    n, k = defaultdict(lambda: [0] * 104), defaultdict(lambda: [0] * 104)
    weekly = Path(data) / "nyc_weekly.csv"
    if weekly.exists():
        for r in csv.DictReader(open(weekly)):
            n[r["complaint_type"]][int(r["week"])] += int(r["n"])
            k[r["complaint_type"]][int(r["week"])] += int(r["k"])
        return n, k
    for f in sorted(glob.glob(str(data) + "/nyc_*-*.csv")):
        for r in csv.DictReader(open(f)):
            w = (date.fromisoformat(r["d"][:10]) - date(2023, 1, 2)).days // 7
            if 0 <= w < 104:
                n[r["complaint_type"]][w] += int(r["n"])
                k[r["complaint_type"]][w] += int(r["k"])
    return n, k


def public(data):
    """{set: {series: weekly values}}"""
    n, k = city_counts(data)
    city = {
        t: [a / b for a, b in zip(k[t], n[t])]
        for t in n
        if min(n[t]) >= 1
        and sum(n[t]) >= 1040
        and 0.05 <= sum(k[t]) / sum(n[t]) <= 0.95
    }
    sales = {
        r[0]: [float(v) for v in r[1:53]]
        for r in list(
            csv.reader(open(str(data) + "/Sales_Transactions_Dataset_Weekly.csv"))
        )[1:]
    }
    return {CITY: city, SALES: {t: v for t, v in sales.items() if mean(v) >= 1}}


# The windows. added.py calls the same four functions, so its rows are read on the same series.
def simulated_random(carried, before, after):
    """{series: whole series of before + after weeks}, nothing changed."""
    rng = Random(1)
    return {i: simulated(before + after, carried, rng) for i in range(N)}


def simulated_worst(carried, before, after, detail=False):
    """{series: [window]}; with detail, [(stretch, start)] in place of the window."""
    rng = Random(2)
    pick = worst_start if detail else after_worst
    return {
        i: [pick(simulated(before + 51 + after, carried, rng), before, after, rng)]
        for i in range(N)
    }


def public_random(series, before, after):
    """({series: [window]}, the same with a step of 1.5 spreads to the better)."""
    rng, w, moved = Random(3), defaultdict(list), defaultdict(list)
    for t, y in series.items():
        for _ in range(STARTS):
            s = rng.randrange(before, len(y) - after + 1)
            x = y[s - before : s + after]
            for way in (1, -1):
                b, a = [way * v for v in x[:before]], [way * v for v in x[before:]]
                w[t].append((b, a))
                moved[t].append((b, [v - 1.5 * spread(x) for v in a]))
    return w, moved


def public_worst(series, before, after, detail=False):
    rng = Random(4)
    pick = worst_start if detail else after_worst
    return {
        t: [
            pick([way * v for v in y], before, after, rng)
            for _ in range(5)
            for way in (1, -1)
        ]
        for t, y in series.items()
    }


def found(windows, spell=False):
    """Is the size of `plan` found 8 times in 10? Asked from the weeks before, added to the weeks after, then read."""
    hit = tried = 0
    for b, a in windows:
        p = ws.plan(b, spell, 10**6, None, PAR)
        if "why" in p or stdev(b) == 0:
            continue
        tried += 1
        hit += (
            ws.read(
                b, [v - p["smallest"][len(a)] for v in a], False, spell, 10**6, PAR
            )["reading"]
            == "better"
        )
    return hit, tried


def main(data, out_dir):
    rows = []
    # 1. False claims and found changes, simulated series
    for carried in CORRELATIONS:
        for before, after in RANDOM_WEEKS:
            w = simulated_random(carried, before, after)
            for change in (0, 1, 1.5) if carried <= 0.2 else (0,):
                record(
                    rows,
                    "simulated",
                    f"correlation {carried}",
                    before,
                    after,
                    "random",
                    change,
                    {
                        i: [(y[:before], [v - change for v in y[before:]])]
                        for i, y in w.items()
                    },
                )
        for before, after in WORST_WEEKS:
            record(
                rows,
                "simulated",
                f"correlation {carried}",
                before,
                after,
                "worst month",
                0,
                simulated_worst(carried, before, after),
            )

    # 2. The same on public series
    sets = public(data)
    for name, series in sets.items():
        q = sorted(ws.carry_over(y) for y in series.values())
        print(
            name,
            "series",
            len(series),
            "correlation quartiles",
            [round(q[len(q) * p // 4], 2) for p in (1, 2, 3)],
        )
        for before, after in RANDOM_WEEKS:
            w, moved = public_random(series, before, after)
            record(rows, name, "", before, after, "random", 0, w)
            record(rows, name, "", before, after, "random", 1.5, moved)
        for before, after in WORST_WEEKS:
            record(
                rows,
                name,
                "",
                before,
                after,
                "worst month",
                0,
                public_worst(series, before, after),
            )

    with open(Path(out_dir) / "rates.csv", "w") as f:
        c = csv.writer(f, lineterminator="\n")
        c.writerow(HEADER)
        c.writerows(rows)

    # 3. Is the size of `plan` found 8 times in 10?
    shapes = {
        "normal, correlation 0": (0, lambda v: v, 0),
        "normal, correlation 0.2": (0.2, lambda v: v, 0),
        "normal, correlation 0.5": (0.5, lambda v: v, 0),
        "skewed (log-normal, 0.6)": (0.2, lambda v: exp(0.6 * v), 0),
        "steady drift to the better, 0.03 a week": (0.2, lambda v: v, -0.03),
        "steady drift to the worse, 0.03 a week": (0.2, lambda v: v, 0.03),
    }
    plan_rows = []
    for before, after in ((26, 12), (26, 18), (12, 8)):
        for name, (carried, make, drift) in shapes.items():
            rng = Random(5)
            ys = [
                [
                    v + drift * i
                    for i, v in enumerate(simulated(before + after, carried, rng, make))
                ]
                for _ in range(N)
            ]
            plan_rows.append(
                (
                    f"{before}+{after}",
                    name,
                    *found([(y[:before], y[before:]) for y in ys]),
                )
            )
        for name, series in sets.items():
            rng, w = Random(6), []
            for y in series.values():
                for _ in range(STARTS):
                    s = rng.randrange(before, len(y) - after + 1)
                    w += [
                        (
                            [z * v for v in y[s - before : s]],
                            [z * v for v in y[s : s + after]],
                        )
                        for z in (1, -1)
                    ]
            plan_rows.append((f"{before}+{after}", name, *found(w)))
    with open(Path(out_dir) / "plan_found.csv", "w") as f:
        c = csv.writer(f, lineterminator="\n")
        c.writerow(["weeks", "series", "found_percent", "found", "tried"])
        for weeks, name, hit, tried in plan_rows:
            print("plan found", weeks, name, f"{100 * hit / tried:.0f}% of {tried}")
            c.writerow([weeks, name, round(100 * hit / tried, 1), hit, tried])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
