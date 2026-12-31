"""Rows B7 and B8 of the declaration of 30 December 2026 (DECLARATION_2026-12-30.md).

    uv run --no-project --with numpy python past_start.py DATA OUT_DIR    (DATA = the folder fetch.sh filled;
                                                                          OUT_DIR holds rates.csv and added_r1.csv)

- declared_b7.csv  B7: a start chosen from the past alone. Selection (a), the worst month so far: going
                   forward through the possible starts, the first whose preceding four weeks have a total
                   worse than every earlier run of four weeks of the stretch. Selection (b), a month over
                   a threshold: the first possible start whose preceding four weeks average worse than
                   all weeks of the stretch before those four, by at least one standard deviation of
                   those earlier weeks. For reference the note's selection, the worst of all possible
                   starts, on the same stretches.
- declared_b8.csv  B8: the two-line rule after the worst month on the windows it reads, with the four
                   weeks left out of its lines and with them left in (the windows of Table 5).

Lower is better, so "worse" is higher. Seeds as declared: B7 simulated 21, resampling of the public sets
22; B8 resampling 24. B8 and the public rows of B7 use the windows, seeds and functions of study.py.

Readings of the declaration that are specific to this program (fixed before the first run)
1. B7 (a): a run of four weeks is "earlier" when it ends before the week of the start; runs that
   overlap the four weeks before the start are among them, the first being weeks 1 to 4 of the
   stretch. "Worse than every earlier run" is a strict inequality.
2. B7 (b): the four weeks must average strictly worse than the earlier weeks, and worse by at least
   one standard deviation of them, equality included; the standard deviation is the sample one
   (divisor n - 1). The first condition matters only where the earlier weeks are all equal.
3. B7, simulated: the readings are those of readings.py, which the tests show to give the note's
   readings. Public sets: the note's own functions, on the stretches `study.public_worst` draws (seed
   4, five a series, both ways round). For the note's selection the rates of "better" and "worse" are
   compared with rates.csv and added_r1.csv, and the column equals_note says whether both are equal.
4. B7, public sets: a series contributes the average over those of its ten stretches that have a start;
   a series with none is left out and counted in the column series_left_out. The share of stretches
   with no start is over all stretches. For the two-line rule the rate on the windows it reads
   averages, within a series, over its windows that are read.
5. B8, simulated: one window a series, so the rate on the windows a version reads is over the series
   that version reads, with a Wilson interval.
6. Rates are written with two decimals; the comparison with the note's files rounds them to one, as
   those files are, and covers "better", "worse" and, for the two-line rule, the share read.
7. Corrected after the first run, under rule 5 of the declaration. The note's selection compares totals
   of four weeks, and two possible starts can have totals that are equal in exact arithmetic (the
   same four values in another order). Which one is then taken depends on how the totals are rounded,
   and Python's built-in sum() changed that in version 3.12. The note's files were made with Python
   3.9; the first run of this program, under 3.14, took another start for five city windows of 730,
   so its windows were not those of Table 5. Now: for the note's selection the totals are added left
   to right, as Python 3.9 adds them, which gives the starts behind the published tables on any
   version; for selections (a) and (b) the totals are exactly rounded sums (math.fsum), so that
   "worse than every earlier run" does not turn on rounding. Both outputs are kept: the first run in
   declared_b7_first_run.csv and declared_b8_first_run.csv.
8. Changed on 31 December 2026, after the rows were reported. The note's own selection was corrected
   in study.py (study.worst_start): exactly rounded totals, and of two possible starts with equal
   totals the earlier, on any version of Python. The note's start is now taken here in the same way,
   so reading 7's left-to-right totals are gone and the reference rows are compared with the corrected
   rates.csv and added_r1.csv. The rows as reported, on the starts of the first posting, are kept in
   declared_b7_as_reported.csv and declared_b8_as_reported.csv; they differ from the present files
   only in lines of the city set under the note's selection. Selections (a) and (b) are untouched.
   The simulated rows take all three selections from cumulative sums (starts_of_many), as before;
   equal totals do not occur there in practice.

Companion code of Zharnikov (2026br); MIT licence.
"""

import csv
import sys
from pathlib import Path
from math import fsum
from random import Random
from statistics import fmean as mean, stdev

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import readings as rd  # noqa: E402
import study as st  # noqa: E402

PAR = st.PAR
N, WORST = 20_000, st.WORST
SELECTIONS = (
    "worst month so far",
    "month over a threshold",
    "worst of all possible starts (the note)",
)
MONTH, SIGN = "4 weeks against 4, sign", "all weeks, sign"
OUT, IN = "two-line rule, 4 weeks left out", "two-line rule, 4 weeks left in"
READINGS = (
    MONTH,
    SIGN,
    OUT,
    IN,
    "chart, limits, month left out",
    "chart, limits",
    "chart, limits and run, month left out",
    "chart, limits and run",
)
# The name each reading has in the note's result files, for the comparison of reading 3 above
IN_NOTE = {OUT: st.TWO_LINE}


def pct(x):
    return round(100 * x, 2)


def note_start(y, before, after):
    """The start the note takes (study.worst_start): the first possible start after the worst total of
    four weeks, the totals exactly rounded (reading 8 above)."""
    return max(
        range(before, len(y) - after + 1),
        key=lambda t: fsum(y[t - WORST : t]),
    )


# The three selections on one stretch (a list), and on many (an array with one stretch a row)
def starts_of(y, before, after):
    """(a, b, the note's start) for one stretch; None where no possible start meets the selection."""
    possible = range(before, len(y) - after + 1)
    total = {t: fsum(y[t - WORST : t]) for t in range(WORST, len(y) + 1)}
    a = next(
        (t for t in possible if all(total[t] > total[u] for u in range(WORST, t))), None
    )
    b = next(
        (
            t
            for t in possible
            if mean(y[t - WORST : t]) > mean(y[: t - WORST])
            and mean(y[t - WORST : t]) >= mean(y[: t - WORST]) + stdev(y[: t - WORST])
        ),
        None,
    )
    return a, b, note_start(y, before, after)


def starts_of_many(y, before, after):
    """The same for an array: three arrays of starts, -1 where there is none."""
    length = y.shape[1]
    possible = np.arange(before, length - after + 1)
    cs = np.concatenate((np.zeros((len(y), 1)), np.cumsum(y, axis=1)), axis=1)
    cs2 = np.concatenate((np.zeros((len(y), 1)), np.cumsum(y * y, axis=1)), axis=1)
    total = np.full(
        (len(y), length + 1), -np.inf
    )  # total[:, t]: the four weeks before week t
    total[:, WORST:] = cs[:, WORST:] - cs[:, :-WORST]
    earlier = np.maximum.accumulate(total, axis=1)[
        :, possible - 1
    ]  # the worst run ending before t
    meets_a = total[:, possible] > earlier
    k = possible - WORST  # the number of weeks before the four
    m = cs[:, k] / k
    sd = np.sqrt((cs2[:, k] - k * m * m) / (k - 1))
    month = total[:, possible] / WORST
    meets_b = (month > m) & (month >= m + sd)

    def first(meets):
        return np.where(meets.any(axis=1), possible[meets.argmax(axis=1)], -1)

    return first(meets_a), first(meets_b), possible[total[:, possible].argmax(axis=1)]


def readings_of_many(before, after):
    """{reading: (better, worse, read)} for arrays of windows."""
    out = {}
    d = after[:, :WORST].mean(axis=1) - before[:, -WORST:].mean(axis=1)
    out[MONTH] = d < 0, d > 0, None
    d = after.mean(axis=1) - before.mean(axis=1)
    out[SIGN] = d < 0, d > 0, None
    for name, spell in ((OUT, True), (IN, False)):
        r = rd.two_line(before, after, PAR, bad_spell=spell)
        out[name] = r["better"], r["worse"], r["read"]
    for run in (False, True):
        for drop in (WORST, 0):
            name = (
                "chart, limits"
                + (" and run" if run else "")
                + (", month left out" if drop else "")
            )
            out[name] = *rd.chart(before, after, run=run, drop=drop), None
    return out


def readings_of_one(before, after):
    """{reading: (better, worse, read)} for one window, by the note's own functions."""
    out = {MONTH: st.month(before, after, True), SIGN: st.sign(before, after, True)}
    out[OUT], out[IN] = st.two_line(before, after, True), st.two_line(
        before, after, False
    )
    for name in READINGS[4:]:
        out[name] = (st.RULES | st.LESS)[name](before, after, True)
    return out


HEAD_B7 = (
    "data,case,weeks,selection,reading,windows,series,series_left_out,stretches_without_a_start,better,better_lo,better_hi,"
    "worse,worse_lo,worse_hi,read,equals_note"
)


def b7_simulated(rows):
    rng = np.random.default_rng(21)
    for carried in st.CORRELATIONS:
        for before, after in st.WORST_WEEKS:
            length = before + 51 + after
            y = np.empty((N, length))
            y[:, 0] = rng.standard_normal(N)
            for t in range(1, length):
                y[:, t] = carried * y[:, t - 1] + (
                    1 - carried**2
                ) ** 0.5 * rng.standard_normal(N)
            for selection, s in zip(SELECTIONS, starts_of_many(y, before, after)):
                has = s >= 0
                window = y[has][
                    np.arange(has.sum())[:, None],
                    s[has][:, None] + np.arange(-before, after),
                ]
                got = readings_of_many(window[:, :before], window[:, before:])
                for name, (better, worse, read) in got.items():
                    subsets = [("all", np.ones(len(window), bool))]
                    if read is not None:
                        subsets.append(("read", read))
                    for label, keep in subsets:
                        n = int(keep.sum())
                        b, w = better[keep].mean(), worse[keep].mean()
                        rows.append(
                            [
                                "simulated",
                                f"correlation {carried}",
                                f"{before}+{after}",
                                selection,
                                name,
                                label,
                                n,
                                "",
                                pct(1 - has.mean()),
                                pct(b),
                                *map(pct, st.wilson(b, n)),
                                pct(w),
                                *map(pct, st.wilson(w, n)),
                                "" if read is None else pct(read.mean()),
                                "",
                            ]
                        )


def note_rates(out_dir):
    """{(data, weeks, the note's name of a reading): (better, worse, read)} from the published result files."""
    found = {}
    for r in csv.DictReader(open(Path(out_dir) / "rates.csv")):
        if r["start"] == "worst month":
            found[r["data"], r["weeks"], r["rule"]] = (
                float(r["better"]),
                float(r["worse"]),
                float(r["read"]),
            )
    for r in csv.DictReader(open(Path(out_dir) / "added_r1.csv")):
        found[r["data"], r["weeks"], r["rule"]] = (
            float(r["better"]),
            float(r["worse"]),
            float(r["read"]),
        )
    return found


def b7_public(rows, data, out_dir):
    rng, published = Random(22), note_rates(out_dir)
    for data_name, series in st.public(data).items():
        for before, after in st.WORST_WEEKS:
            stretches = st.public_worst(series, before, after, detail=True)
            chosen = {
                t: [starts_of(y, before, after) for y, _ in w]
                for t, w in stretches.items()
            }
            for k, selection in enumerate(SELECTIONS):
                got, missing, count = {}, 0, 0
                for t, w in stretches.items():
                    got[t] = []
                    for (y, _), c in zip(w, chosen[t]):
                        count += 1
                        if c[k] is None:
                            missing += 1
                        else:
                            s = c[k]
                            got[t].append(
                                readings_of_one(y[s - before : s], y[s : s + after])
                            )
                for name in READINGS:
                    for label in ("all", "read") if name in (OUT, IN) else ("all",):
                        per = []
                        for results in got.values():
                            kept = [
                                r[name] for r in results if label == "all" or r[name][2]
                            ]
                            if kept:
                                per.append(
                                    [mean(x[0] for x in kept), mean(x[1] for x in kept)]
                                )
                        cells, raw = [], []
                        for i in (0, 1):
                            v = [p[i] for p in per]
                            boot = sorted(
                                mean(rng.choices(v, k=len(v))) for _ in range(500)
                            )
                            cells += [pct(mean(v)), pct(boot[12]), pct(boot[487])]
                            raw.append(round(100 * mean(v), 1))
                        read = ""
                        if name in (OUT, IN):
                            share = mean(
                                mean(r[name][2] for r in results)
                                for results in got.values()
                                if results
                            )
                            read = pct(share)
                            raw.append(round(100 * share, 1))
                        equal = ""
                        if k == 2 and label == "all":
                            want = published[
                                data_name, f"{before}+{after}", IN_NOTE.get(name, name)
                            ][: len(raw)]
                            equal = (
                                "yes"
                                if tuple(raw) == want
                                else f"NO: the note has {want}"
                            )
                        rows.append(
                            [
                                data_name,
                                "",
                                f"{before}+{after}",
                                selection,
                                name,
                                label,
                                len(per),
                                len(got) - len(per),
                                pct(missing / count),
                                *cells,
                                read,
                                equal,
                            ]
                        )


def b8(rows, data):
    rng = Random(24)
    cases = [
        ("simulated", f"correlation {c}", w, st.simulated_worst(c, *w, detail=True))
        for c in st.CORRELATIONS
        for w in st.WORST_WEEKS
    ]
    for name, series in st.public(data).items():
        cases += [
            (name, "", w, st.public_worst(series, *w, detail=True))
            for w in st.WORST_WEEKS
        ]
    for data_name, case, (before, after), detail in cases:
        got = {}
        for t, w in detail.items():
            got[t] = []
            for y, _ in w:
                s = note_start(y, before, after)
                b, a = y[s - before : s], y[s : s + after]
                got[t].append((st.two_line(b, a, True), st.two_line(b, a, False)))
        both = lambda r: r[0][2] and r[1][2]  # noqa: E731
        for k, name in enumerate((OUT, IN)):
            for label, keep in (
                ("it reads", lambda r, k=k: r[k][2]),
                ("both read", both),
            ):
                per = [
                    mean(r[k][0] for r in results if keep(r))
                    for results in got.values()
                    if any(keep(r) for r in results)
                ]
                share = mean(
                    mean(bool(keep(r)) for r in results) for results in got.values()
                )
                if data_name == "simulated":
                    low, high = st.wilson(mean(per), len(per))
                else:
                    boot = sorted(
                        mean(rng.choices(per, k=len(per))) for _ in range(500)
                    )
                    low, high = boot[12], boot[487]
                rows.append(
                    [
                        data_name,
                        case,
                        f"{before}+{after}",
                        name,
                        label,
                        len(per),
                        len(got) - len(per),
                        pct(mean(per)),
                        pct(low),
                        pct(high),
                        pct(share),
                    ]
                )


def write(path, header, rows):
    with open(path, "w") as f:
        c = csv.writer(f, lineterminator="\n")
        c.writerow(header.split(","))
        c.writerows(rows)
    print(path.name, len(rows), "lines")


def main(data, out_dir):
    out = Path(out_dir)
    rows = []
    b7_simulated(rows)
    b7_public(rows, data, out_dir)
    write(out / "declared_b7.csv", HEAD_B7, rows)
    rows = []
    b8(rows, data)
    write(
        out / "declared_b8.csv",
        "data,case,weeks,rule,windows,series,series_left_out,better,better_lo,better_hi,windows_share",
        rows,
    )


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
