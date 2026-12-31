"""Row B2 of the declaration of 30 December 2026 (DECLARATION_2026-12-30.md): a reading repeated every week.

    python3 -I repeated.py DATA OUT_DIR        (DATA = the folder fetch.sh filled; about ten minutes)

With 26 and with 12 weeks before, the two-line rule (two_line_rule.read, unchanged) is read after each
week from the 8th to the 26th week after, each time on all the weeks after so far and with the count
needed for that number of weeks. A claim in either direction stops the series. Writes
OUT_DIR/declared_b2.csv: for weeks 8, 12, 18 and 26 the share of series with a claim by that week,
beside the rate of a single reading made at that week on the same series, over all windows and over
the windows the rule reads; and both chart readings of the note once at each of the four weeks.

Standard library only. Seeds as declared: simulated series 13, starts on the public sets 14,
resampling 15. One generator a seed runs through the cases in the order of the loops below.

Readings of the declaration that are specific to this program (fixed before the first run)
1. Whether the rule reads a window depends on the weeks before alone, so a window is read at every
   week or at none.
2. "Better" for the repeated reading is the direction of the first claim. For the single reading and
   for the charts it is the reading at that week; a chart can say better and worse in one window.
3. Sales, 26 + 26: a series of 52 weeks has one possible start; it is drawn ten times like any other,
   so its 20 windows are two distinct windows counted ten times each.
4. Public sets, windows the rule reads: a series with no window that the rule reads is left out of
   that average; the column `series` gives the number of series kept.
5. Rates are written with two decimals.
6. The second program for the simulated rows is check_declared.py (40,000 series a case, its own seed).

Companion code of Zharnikov (2026br); MIT licence.
"""

import csv
import sys
from pathlib import Path
from random import Random
from statistics import fmean as mean

sys.path.insert(0, str(Path(__file__).resolve().parent))
import study as st  # noqa: E402

ws, PAR = st.ws, st.PAR
N, LAST, FIRST = 20_000, 26, 8
AT = (8, 12, 18, 26)
BEFORE = (26, 12)
REPEATED, SINGLE = "two-line rule, repeated", "two-line rule, single"
CHARTS = ("chart, limits", "chart, limits and run")


def follow(before, after):
    """(read, {(reading name, week): (either, better)}) for one window of len(before) + 26 weeks."""
    out, first = {}, None
    for week in range(FIRST, LAST + 1):
        r = ws.read(before, after[:week], False, False, 10**6, PAR)
        if "why" in r:
            first = "refused"
            break
        if first is None and r["reading"] != ws.NOT_APART:
            first = r["reading"]
        if week in AT:
            out[REPEATED, week] = (first is not None, first == "better")
            out[SINGLE, week] = (r["reading"] != ws.NOT_APART, r["reading"] == "better")
    if first == "refused":
        for week in AT:
            out[REPEATED, week] = out[SINGLE, week] = (False, False)
    for name in CHARTS:
        for week in AT:
            better, worse, _ = st.RULES[name](before, after[:week], False)
            out[name, week] = (better or worse, better)
    return first != "refused", out


def public_windows(series, before, rng):
    """{series: [(before, after)]}: ten random starts a series, each read both ways round."""
    windows = {}
    for t, y in series.items():
        windows[t] = []
        for _ in range(st.STARTS):
            s = rng.randrange(before, len(y) - LAST + 1)
            x = y[s - before : s + LAST]
            for way in (1, -1):
                windows[t].append(
                    ([way * v for v in x[:before]], [way * v for v in x[before:]])
                )
    return windows


def record(rows, data, case, before, windows, is_simulated, rng):
    """windows: {series: [(before, after)]}. Rates are averaged within a series, then over series."""
    got = {t: [follow(b, a) for b, a in w] for t, w in windows.items()}
    for name in (REPEATED, SINGLE, *CHARTS):
        for subset in ("all", "read") if name in (REPEATED, SINGLE) else ("all",):
            for week in AT:
                per = []
                for results in got.values():
                    kept = [
                        out[name, week]
                        for read, out in results
                        if subset == "all" or read
                    ]
                    if kept:
                        per.append([mean(k[i] for k in kept) for i in (0, 1)])
                cells = []
                for i in (0, 1):
                    v = [p[i] for p in per]
                    if is_simulated:
                        low, high = st.wilson(mean(v), len(v))
                    else:
                        b = sorted(mean(rng.choices(v, k=len(v))) for _ in range(500))
                        low, high = b[12], b[487]
                    cells += [round(100 * x, 2) for x in (mean(v), low, high)]
                rows.append(
                    [
                        data,
                        case,
                        f"{before}+{LAST}",
                        name,
                        subset,
                        week,
                        len(per),
                        *cells,
                    ]
                )


def main(data, out_dir):
    rows, draw, starts, resample = [], Random(13), Random(14), Random(15)
    for carried in st.CORRELATIONS:
        for before in BEFORE:
            windows = {}
            for i in range(N):
                y = st.simulated(before + LAST, carried, draw)
                windows[i] = [(y[:before], y[before:])]
            record(
                rows,
                "simulated",
                f"correlation {carried}",
                before,
                windows,
                True,
                resample,
            )
            print("simulated", carried, before, flush=True)
    for name, series in st.public(data).items():
        for before in BEFORE:
            record(
                rows,
                name,
                "",
                before,
                public_windows(series, before, starts),
                False,
                resample,
            )
            print(name, before, flush=True)
    with open(Path(out_dir) / "declared_b2.csv", "w") as f:
        c = csv.writer(f, lineterminator="\n")
        c.writerow(
            "data,case,weeks,reading,windows,week,series,either,either_lo,either_hi,"
            "better,better_lo,better_hi".split(",")
        )
        c.writerows(rows)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
