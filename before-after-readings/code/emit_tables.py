"""Write the paper's tables 2 to 8 as Markdown from the result files, so the text cannot drift from them.

    python3 -I emit_tables.py TABLES_DIR        (reads the CSV files there, writes paper_tables.md beside them)

Computes nothing: every cell is a value of rates.csv, added_*.csv, planning.csv or plan_found.csv.
Standard library only. Companion code of Zharnikov (2026br); MIT licence.
"""

import csv
import sys
from pathlib import Path

CITY, SALES = "New York requests, share closed in 7 days", "Sales, items a week"
NAMES = {CITY: "City requests", SALES: "Product sales"}


def load(path):
    return list(csv.DictReader(open(path)))


def label(data, case):
    if data == "simulated":
        r = case.split()[1]
        return "Simulated, $r$ = " + ("0" if r == "0" else r.lstrip("0"))
    return NAMES[data]


def cell(r, col, with_interval):
    return f"{r[col]} [{r[col + '_lo']}, {r[col + '_hi']}]" if with_interval else r[col]


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    return "\n".join(out + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])


def main(tables):
    t = Path(tables)
    rates, r1, r2 = (
        load(t / "rates.csv"),
        load(t / "added_r1.csv"),
        load(t / "added_r2.csv"),
    )
    d1, r4, plan, found = (
        load(t / "added_d1.csv"),
        load(t / "added_r4.csv"),
        load(t / "planning.csv"),
        load(t / "plan_found.csv"),
    )

    def rate(data, case, weeks, start, change, rule):
        return next(
            r
            for r in rates
            if (r["data"], r["case"], r["weeks"], r["start"], r["change"], r["rule"])
            == (data, case, weeks, start, str(change), rule)
        )

    def read_row(data, case, weeks, change, rule):
        return next(
            r
            for r in r2
            if (
                r["data"],
                r["case"],
                r["weeks"],
                r["change"],
                r["rule"],
                r["windows_used"],
            )
            == (data, case, weeks, str(change), rule, "read")
        )

    cases = [("simulated", f"correlation {c}") for c in ("0", "0.2", "0.5", "0.8")] + [
        (CITY, ""),
        (SALES, ""),
    ]
    out = []

    rows = []
    for data, case in cases:
        for weeks in ("26+12", "12+8"):
            pub = data != "simulated"
            two = rate(data, case, weeks, "random", 0, "two-line rule")
            rows.append(
                [
                    label(data, case),
                    weeks.replace("+", " + "),
                    cell(two, "either", pub),
                    two["read"],
                    cell(
                        read_row(data, case, weeks, 0, "two-line rule"), "either", pub
                    ),
                    cell(
                        rate(data, case, weeks, "random", 0, "chart, limits"),
                        "either",
                        pub,
                    ),
                    cell(
                        rate(data, case, weeks, "random", 0, "chart, limits and run"),
                        "either",
                        pub,
                    ),
                ]
            )
    out.append("TABLE 2\n" + table(
        ["Series", "Weeks", "Two-line rule, all windows", "Windows it reads", "Two-line rule, windows it reads",
         "Chart, limits", "Chart, limits and run"], rows))  # fmt: skip

    rows = []
    for data, case in cases:
        if case in ("correlation 0.5", "correlation 0.8"):
            continue
        for weeks in ("26+12", "12+8"):
            rows.append(
                [
                    label(data, case),
                    weeks.replace("+", " + "),
                    rate(data, case, weeks, "random", 1.5, "two-line rule")["better"],
                    read_row(data, case, weeks, 1.5, "two-line rule")["better"],
                    rate(data, case, weeks, "random", 1.5, "chart, limits")["better"],
                    read_row(data, case, weeks, 1.5, "chart, limits")["better"],
                    rate(data, case, weeks, "random", 1.5, "chart, limits and run")[
                        "better"
                    ],
                    read_row(data, case, weeks, 1.5, "chart, limits and run")["better"],
                ]
            )
    out.append("TABLE 3\n" + table(
        ["Series", "Weeks", "Two-line rule, all", "Two-line rule, read", "Chart, limits, all", "Chart, limits, read",
         "Chart, limits and run, all", "Chart, limits and run, read"], rows))  # fmt: skip

    rows = [
        [
            label(r["data"], r["case"]),
            r["weeks"].replace("+", " + "),
            int(r["windows"]) - int(r["edge_windows"]),
            r["edge_percent"],
            r["better_away_percent"],
            r["ties_away_percent"],
            r["worse_away_windows"],
            r["better_at_edge_percent"],
            r["better_percent"],
        ]
        for r in d1
    ]
    out.append("TABLE 4\n" + table(
        ["Series", "Weeks", "Windows away from the edge", "Start at the edge", "Better, away from the edge", "Equal, away from the edge",
         "Worse, away from the edge (windows)", "Better, at the edge", "Better, all windows"], rows))  # fmt: skip

    rows = []
    for data, case in cases:
        for weeks in ("26+12", "16+8"):
            pub = data != "simulated"

            def one(rule):
                return cell(
                    rate(data, case, weeks, "worst month", 0, rule), "better", pub
                )

            left = {
                r["rule"]: r
                for r in r1
                if (r["data"], r["case"], r["weeks"]) == (data, case, weeks)
            }
            rows.append(
                [
                    label(data, case),
                    weeks.replace("+", " + "),
                    cell(left["two-line rule, 4 weeks left out"], "better", pub),
                    cell(left["two-line rule, 4 weeks left in"], "better", pub),
                    one("chart, limits, month left out"),
                    one("chart, limits"),
                    one("chart, limits and run, month left out"),
                    one("chart, limits and run"),
                ]
            )
    out.append("TABLE 5\n" + table(
        ["Series", "Weeks", "Two-line rule, left out", "Two-line rule, left in", "Chart, limits, left out",
         "Chart, limits, left in", "Chart, limits and run, left out", "Chart, limits and run, left in"], rows))  # fmt: skip

    waits = ("8", "12", "13", "18", "23", "26")
    rows = [
        [w]
        + [
            next(
                p["smallest_change_spreads"]
                for p in plan
                if p["weeks_before"] == w and p["weeks_after"] == a
            )
            for a in waits
        ]
        for w in ("12", "26", "52")
    ]
    out.append(
        "TABLE 6\n"
        + table(["Weeks before"] + [f"{a} weeks after" for a in waits], rows)
    )

    names = {
        "normal, correlation 0": "Normal, $r$ = 0",
        "normal, correlation 0.2": "Normal, $r$ = .2",
        "skewed (log-normal, 0.6)": "Skewed, $r$ = .2",
        "steady drift to the better, 0.03 a week": "Drift to the better, 0.03 spreads a week",
        SALES: "Product sales",
        "normal, correlation 0.5": "Normal, $r$ = .5",
        CITY: "City requests",
        "steady drift to the worse, 0.03 a week": "Drift to the worse, 0.03 spreads a week",
    }
    rows = [
        [shown] + [next(f["found_percent"] for f in found if f["weeks"] == w and f["series"] == name) for w in ("26+12", "26+18", "12+8")]
        for name, shown in names.items()
    ]  # fmt: skip
    out.append("TABLE 7\n" + table(["Series", "26 + 12", "26 + 18", "12 + 8"], rows))

    rows = []
    for c in ("0", "0.2", "0.5", "0.8"):
        get = {
            r["weeks_before"]: r["passed_percent"]
            for r in r4
            if r["case"] == f"correlation {c}"
        }
        rows.append(["0" if c == "0" else c.lstrip("0"), get["26"], get["12"]])
    out.append(
        "TABLE 8\n"
        + table(
            [
                "True correlation of neighbouring weeks",
                "26 weeks before",
                "12 weeks before",
            ],
            rows,
        )
    )

    (t / "paper_tables.md").write_text("\n\n".join(out) + "\n")
    print("\n\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1])
