"""The simulated rows of B2 and B4 from the first programs beside the second program (declaration of 30 December 2026).

    python3 -I compare_programs.py OUT_DIR      (reads declared_b2.csv, declared_b4.csv and check_declared.csv there)

Writes OUT_DIR/declared_check.csv, one line for each rate both programs give, and prints the lines on
which they disagree before anything else. Fixed before the first run: two rates disagree "beyond the
intervals" when their 95% Wilson intervals, each computed here from the rate and its number of series,
do not overlap. The share of series the two-line rule reads is compared in the same way, from the
numbers of series in the lines for all windows and for the windows read. The first programs draw 20,000 series a case and the second 40,000, with different
seeds. The reading "regression, reml, end value kept" of the first program has no counterpart in the
second and is not compared. Computes nothing else. Standard library only.

Companion code of Zharnikov (2026br); MIT licence.
"""

import csv
import sys
from pathlib import Path


def wilson(percent, n):
    p, z = percent / 100, 1.96
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5 / (1 + z * z / n)
    return 100 * max(0.0, centre - half), 100 * min(1.0, centre + half)


def main(out_dir):
    out = Path(out_dir)
    first = {}
    for r in csv.DictReader(open(out / "declared_b2.csv")):
        if r["data"] == "simulated":
            key = (
                "B2",
                r["case"],
                r["weeks"],
                r["reading"],
                r["windows"],
                "0",
                r["week"],
            )
            first[key] = r
    for r in csv.DictReader(open(out / "declared_b4.csv")):
        if r["data"] == "simulated":
            first[
                "B4", r["case"], r["weeks"], r["reading"], r["windows"], r["change"], ""
            ] = r
    lines, seen, second = [], set(), {}
    for r in csv.DictReader(open(out / "check_declared.csv")):
        key = (
            r["row"],
            r["case"],
            r["weeks"],
            r["reading"],
            r["windows"],
            r["change"],
            r["week"],
        )
        seen.add(key)
        second[key] = r
        if key not in first:
            lines.append(
                [*key, "", "", "", "", "", "", "", "", "", "only in the second program"]
            )
            continue
        for quantity in ("either", "better", "not_converged"):
            a, b = first[key].get(quantity, ""), r[quantity]
            if a == "" or b == "":
                continue
            a, b, n, m = float(a), float(b), int(first[key]["series"]), int(r["series"])
            (alo, ahi), (blo, bhi) = wilson(a, n), wilson(b, m)
            apart = alo > bhi or blo > ahi
            lines.append(
                [
                    *key,
                    quantity,
                    a,
                    f"{alo:.2f}",
                    f"{ahi:.2f}",
                    n,
                    b,
                    f"{blo:.2f}",
                    f"{bhi:.2f}",
                    m,
                    "DISAGREE" if apart else "",
                ]
            )
    for key in first:  # the share of series the rule reads, from the numbers of series
        if key[4] != "read" or key[3] not in ("two-line rule", "two-line rule, single"):
            continue
        whole = (*key[:4], "all", *key[5:])
        if key[5] != "0" or key[6] not in ("", "8") or key not in seen:
            continue
        n, m = int(first[whole]["series"]), int(second[whole]["series"])
        a, b = 100 * int(first[key]["series"]) / n, 100 * int(second[key]["series"]) / m
        (alo, ahi), (blo, bhi) = wilson(a, n), wilson(b, m)
        apart = alo > bhi or blo > ahi
        lines.append(
            [
                *key[:4],
                "all",
                *key[5:],
                "read",
                f"{a:.2f}",
                f"{alo:.2f}",
                f"{ahi:.2f}",
                n,
                f"{b:.2f}",
                f"{blo:.2f}",
                f"{bhi:.2f}",
                m,
                "DISAGREE" if apart else "",
            ]
        )
    for key in first:
        if key not in seen and "end value kept" not in key[3]:
            lines.append(
                [*key, "", "", "", "", "", "", "", "", "", "only in the first program"]
            )
    lines.sort(key=lambda x: x[-1] == "")
    with open(out / "declared_check.csv", "w") as f:
        c = csv.writer(f, lineterminator="\n")
        c.writerow(
            "row,case,weeks,reading,windows,change,week,quantity,first,first_lo,first_hi,first_series,"
            "second,second_lo,second_hi,second_series,note".split(",")
        )
        c.writerows(lines)
    marked = [x for x in lines if x[-1]]
    print(f"{len(lines)} rates compared; {len(marked)} marked")
    for x in marked:
        print(" ", *x)


if __name__ == "__main__":
    main(sys.argv[1])
