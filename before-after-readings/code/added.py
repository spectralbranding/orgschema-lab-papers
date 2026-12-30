"""The rows declared on 2026-12-29, before this program existed (DECLARATION.md).

    python3 -I added.py DATA OUT_DIR        (DATA = the folder fetch.sh filled; about two minutes)

It reads the same series, seeds and windows as study.py and changes none of that program's rows.

- added_d1.csv  D1: the count behind "four weeks against four" after the worst month. A start is at
  the edge when it is one of the last four possible starts; only then are the four weeks after it not
  themselves the four weeks before a possible start.
- added_r1.csv  R1: the two-line rule after the worst month with the four weeks left in its lines,
  beside the reading with them left out.
- added_r2.csv  R2: every reading on the windows the two-line rule agrees to read, beside all windows.
- added_r4.csv  R4: the share of simulated series whose weeks before pass the limit on the correlation
  of neighbouring weeks.

Standard library only. Companion code of Zharnikov (2026br); MIT licence.
"""

import csv
import sys
from pathlib import Path
from random import Random
from statistics import fmean as mean

sys.path.insert(0, str(Path(__file__).resolve().parent))
import study as st  # noqa: E402

ws, PAR = st.ws, st.PAR


def pct(x):
    return round(100 * x, 1)


def interval(values, is_simulated, rng):
    """(rate, low, high) in percent: normal approximation for simulated series, whole series resampled otherwise."""
    m = mean(values)
    if is_simulated:
        half = 1.96 * (m * (1 - m) / len(values)) ** 0.5
        return pct(m), pct(max(0, m - half)), pct(min(1, m + half))
    b = sorted(mean(rng.choices(values, k=len(values))) for _ in range(500))
    return pct(m), pct(b[12]), pct(b[487])


def sets_of_windows(data):
    """(label, case, weeks, is_simulated, random windows, the same with a step of 1.5, worst-month detail)."""
    for carried in st.CORRELATIONS:
        for k, (before, after) in enumerate(st.RANDOM_WEEKS):
            y = st.simulated_random(carried, before, after)
            w = {i: [(v[:before], v[before:])] for i, v in y.items()}
            moved = {
                i: [(v[:before], [x - 1.5 for x in v[before:]])] for i, v in y.items()
            }
            wb, wa = st.WORST_WEEKS[k]
            yield "simulated", f"correlation {carried}", (
                before,
                after,
            ), True, w, moved, (
                wb,
                wa,
                st.simulated_worst(carried, wb, wa, detail=True),
            )
    for name, series in st.public(data).items():
        for k, (before, after) in enumerate(st.RANDOM_WEEKS):
            w, moved = st.public_random(series, before, after)
            wb, wa = st.WORST_WEEKS[k]
            yield name, "", (before, after), False, w, moved, (
                wb,
                wa,
                st.public_worst(series, wb, wa, detail=True),
            )


def d1(detail, before, after):
    """Counts over all windows: (windows, at the edge, ties, better, better at the edge, edge windows that are
    better or tied, better away from the edge, ties away from the edge)."""
    n = edge = ties = better = edge_better = inner_better = inner_ties = 0
    for windows in detail.values():
        for y, s in windows:
            last = len(y) - after  # the last possible start
            at_edge = s + st.WORST > last
            d = mean(y[s : s + st.WORST]) - mean(y[s - st.WORST : s])
            n += 1
            edge += at_edge
            ties += d == 0
            better += d < 0
            edge_better += at_edge and d < 0
            inner_better += (not at_edge) and d < 0
            inner_ties += (not at_edge) and d == 0
    return n, edge, ties, better, edge_better, inner_better, inner_ties


def main(data, out_dir):
    out = Path(out_dir)
    rows_d1, rows_r1, rows_r2, rows_r4 = [], [], [], []
    for (
        label,
        case,
        (before, after),
        is_sim,
        w,
        moved,
        (wb, wa, detail),
    ) in sets_of_windows(data):
        rng = Random(8)
        # D1
        n, edge, ties, better, edge_better, inner_better, inner_ties = d1(
            detail, wb, wa
        )
        inner = n - edge
        rows_d1.append(
            [
                label,
                case,
                f"{wb}+{wa}",
                n,
                edge,
                pct(edge / n),
                pct(ties / n),
                pct(better / n),
                pct(edge_better / edge) if edge else "",
                pct(inner_better / inner),
                pct(inner_ties / inner),
                inner
                - inner_better
                - inner_ties,  # windows away from the edge that are worse: the argument says 0
            ]
        )
        # R1
        for name, spell in (
            ("two-line rule, 4 weeks left out", True),
            ("two-line rule, 4 weeks left in", False),
        ):
            per = []
            for windows in detail.values():
                got = [
                    st.two_line(y[s - wb : s], y[s : s + wa], spell) for y, s in windows
                ]
                per.append([mean(g[k] for g in got) for k in range(3)])
            rows_r1.append(
                [
                    label,
                    case,
                    f"{wb}+{wa}",
                    name,
                    len(per),
                    *interval([p[0] for p in per], is_sim, rng),
                    pct(mean(p[1] for p in per)),
                    pct(mean(p[2] for p in per)),
                ]
            )
        # R2
        readable = {
            t: [st.two_line(b, a, False)[2] for b, a in ws_] for t, ws_ in w.items()
        }
        for change, windows in ((0, w), (1.5, moved)):
            if is_sim and change and case not in ("correlation 0", "correlation 0.2"):
                continue
            for name, rule in st.RULES.items():
                for subset in ("all", "read"):
                    per = []
                    for t, ws_ in windows.items():
                        keep = [
                            i
                            for i in range(len(ws_))
                            if subset == "all" or readable[t][i]
                        ]
                        if not keep:
                            continue
                        got = [rule(*ws_[i], False) for i in keep]
                        per.append(
                            [
                                mean(g[0] for g in got),
                                mean(g[1] for g in got),
                                mean(g[0] or g[1] for g in got),
                            ]
                        )
                    count = sum(
                        len(v) if subset == "all" else sum(readable[t])
                        for t, v in windows.items()
                    )
                    rows_r2.append(
                        [
                            label,
                            case,
                            f"{before}+{after}",
                            change,
                            name,
                            subset,
                            len(per),
                            count,
                            *interval([p[0] for p in per], is_sim, rng),
                            pct(mean(p[1] for p in per)),
                            *interval([p[2] for p in per], is_sim, rng),
                        ]
                    )
        # R4
        if is_sim:
            passed = sum(sum(v) for v in readable.values())
            rows_r4.append(
                [case, before, len(readable), passed, pct(passed / len(readable))]
            )

    def write(name, header, rows):
        with open(out / name, "w") as f:
            c = csv.writer(f, lineterminator="\n")
            c.writerow(header.split(","))
            c.writerows(rows)

    write(
        "added_d1.csv",
        "data,case,weeks,windows,edge_windows,edge_percent,ties_percent,better_percent,better_at_edge_percent,"
        "better_away_percent,ties_away_percent,worse_away_windows",
        rows_d1,
    )
    write(
        "added_r1.csv",
        "data,case,weeks,rule,series,better,better_lo,better_hi,worse,read",
        rows_r1,
    )
    write(
        "added_r2.csv",
        "data,case,weeks,change,rule,windows_used,series,windows,better,better_lo,better_hi,worse,"
        "either,either_lo,either_hi",
        rows_r2,
    )
    write("added_r4.csv", "case,weeks_before,series,passed,passed_percent", rows_r4)
    for name in ("added_d1.csv", "added_r1.csv", "added_r4.csv"):
        print(name)
        print((out / name).read_text())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
