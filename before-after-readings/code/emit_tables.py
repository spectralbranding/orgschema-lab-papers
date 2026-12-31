"""Write the paper's tables 2 to 17 as Markdown from the result files, so the text cannot drift from them.

    python3 -I emit_tables.py TABLES_DIR        (reads the CSV files there, writes paper_tables.md beside them)

Tables 2 to 8 compute nothing: every cell is a value of rates.csv, added_*.csv, planning.csv or
plan_found.csv. Tables 9 to 17 are the rows declared on 30 December 2026, from the declared_*.csv files
(all 29 tables of those rows are in declared_tables.md, written by emit_declared.py). Their cells are
values of those files rounded from two decimals to one; Table 13 gives the lowest and the highest of
four cases, and Table 12 rounds a step to two decimals. They are left out, and named, where a
declared file is absent. Standard library only. Companion code of Zharnikov (2026br); MIT licence.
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


READINGS = {
    "two-line rule": "Two-line rule",
    "chart, limits": "Chart, limits",
    "chart, limits and run": "Chart, limits and run",
    "run alone": "Run of eight alone",
    "run-chart rules": "Run-chart rules",
    "cusum, h 4": "Cusum, $h$ = 4",
    "cusum, h 5": "Cusum, $h$ = 5",
    "cusum": "Cusum",
    "ewma, lambda 0.2": "Weighted, $\\lambda$ = 0.2",
    "ewma, lambda 0.3": "Weighted, $\\lambda$ = 0.3",
    "regression, ols": "Least squares",
    "regression, prais-winsten": "Prais–Winsten",
    "regression, reml": "Restricted likelihood",
    "regression, reml, end value kept": "The same, end kept",
}
ALL_READINGS = [k for k in READINGS if k != "cusum"]
MATCHED = (
    "two-line rule",
    "chart, limits",
    "cusum",
    "ewma, lambda 0.2",
    "ewma, lambda 0.3",
    "regression, ols",
    "regression, reml",
)
PUBLIC = (CITY, SALES)
A, B, NOTE = (
    "worst month so far",
    "month over a threshold",
    "worst of all possible starts (the note)",
)
OUT, IN = "two-line rule, 4 weeks left out", "two-line rule, 4 weeks left in"


def one(x):
    return f"{float(x):.1f}"


def short(case):
    """'correlation 0.2' as it stands in a column heading."""
    r = case.split()[1]
    return "$r$ = " + ("0" if r == "0" else r.lstrip("0"))


def pick(rows, **want):
    return next(r for r in rows if all(r[k] == str(v) for k, v in want.items()))


def with_interval(r, col):
    return f"{one(r[col])} [{one(r[col + '_lo'])}, {one(r[col + '_hi'])}]"


def declared(t):
    """Tables 9 to 17, each from one declared result file."""
    files = ("b2", "b3_steps", "b4", "b5", "b7", "b8")
    absent = [f for f in files if not (t / f"declared_{f}.csv").exists()]
    if absent:
        return [
            "TABLES 9 TO 17 are left out: no declared_" + ", ".join(absent) + ".csv"
        ]
    b2, b3, b4, b5, b7, b8 = (load(t / f"declared_{f}.csv") for f in files)
    spaced = lambda w: w.replace("+", " + ")  # noqa: E731
    cases = [("simulated", f"correlation {c}") for c in ("0", "0.2", "0.5", "0.8")] + [
        (CITY, ""),
        (SALES, ""),
    ]
    out = []

    # Table 9 (row B2): a claim by a given week, beside a single reading, on the windows the rule reads
    rows = []
    for data, case in cases:
        for weeks in ("26+26", "12+26"):
            get = lambda reading, week: one(  # noqa: E731
                pick(
                    b2,
                    data=data,
                    case=case,
                    weeks=weeks,
                    reading=reading,
                    windows="read",
                    week=week,
                )["either"]
            )
            rows.append(
                [label(data, case), spaced(weeks)]
                + [get("two-line rule, repeated", w) for w in (8, 12, 18, 26)]
                + [get("two-line rule, single", w) for w in (8, 12, 18, 26)]
            )
    out.append("TABLE 9\n" + table(
        ["Series", "Weeks"] + [f"By week {w}" for w in (8, 12, 18, 26)] + [f"Single, week {w}" for w in (8, 12, 18, 26)],
        rows))  # fmt: skip

    # Table 10 (row B4): nothing changed, simulated series, the windows the two-line rule reads
    sim = [
        (f"correlation {c}", w)
        for c in ("0", "0.2", "0.5", "0.8")
        for w in ("26+12", "12+8")
    ]
    rows = [
        [READINGS[k]]
        + [
            one(
                pick(
                    b4,
                    data="simulated",
                    case=c,
                    weeks=w,
                    change=0,
                    reading=k,
                    windows="read",
                )["either"]
            )
            for c, w in sim
        ]
        for k in ALL_READINGS
    ]
    out.append(
        "TABLE 10\n"
        + table(["Reading"] + [f"{short(c)}, {spaced(w)}" for c, w in sim], rows)
    )

    # Table 11 (row B4): the same on the public sets
    pub = [(d, w) for d in PUBLIC for w in ("26+12", "12+8")]
    rows = [
        [READINGS[k]]
        + [
            with_interval(
                pick(b4, data=d, weeks=w, change=0, reading=k, windows="read"), "either"
            )
            for d, w in pub
        ]
        for k in ALL_READINGS
    ]
    out.append(
        "TABLE 11\n"
        + table(["Reading"] + [f"{NAMES[d]}, {spaced(w)}" for d, w in pub], rows)
    )

    # Table 12 (row B3): the smallest step read as better in 80% of windows, every reading set to 5%
    three = [
        (f"correlation {c}", w) for c in ("0", "0.2", "0.5") for w in ("26+12", "12+8")
    ]

    def step(case, weeks, reading):
        v = pick(b3, case=case, weeks=weeks, reading=reading, setting="matched")[
            "step_read_better_in_80"
        ]
        return v if v.startswith("over") else f"{float(v):.2f}"

    rows = [[READINGS[k]] + [step(c, w, k) for c, w in three] for k in MATCHED]
    out.append(
        "TABLE 12\n"
        + table(["Reading"] + [f"{short(c)}, {spaced(w)}" for c, w in three], rows)
    )

    # Table 13 (row B5a): other shapes; lowest and highest of the four cases, windows the rule reads
    four = [(f"correlation {c}", w) for c in ("0", "0.2") for w in ("26+12", "12+8")]

    def span(reading, change, col):
        v = [
            float(
                pick(
                    b5,
                    part="B5a",
                    case=c,
                    weeks=w,
                    change=change,
                    reading=reading,
                    windows="read",
                )[col]
            )
            for c, w in four
        ]
        return f"{min(v):.1f} to {max(v):.1f}"

    rows = [
        [READINGS[k], span(k, "no change", "either")]
        + [span(k, shape, "better") for shape in ("step", "late step", "fading change")]
        for k in ALL_READINGS
    ]
    out.append("TABLE 13\n" + table(
        ["Reading", "Nothing changed, either direction", "Step, read as better", "Late step, read as better",
         "Fading change, read as better"], rows))  # fmt: skip

    # Table 14 (row B5b): a yearly wave, nothing changed, the windows the rule reads
    waves = [
        (f"correlation {c}", h, w)
        for c in ("0", "0.2")
        for h in ("0.5", "1.0")
        for w in ("26+12", "12+8")
    ]
    season = lambda k, c, h, w: pick(  # noqa: E731
        b5,
        part="B5b",
        case=c,
        season_height=h,
        weeks=w,
        change="no change",
        reading=k,
        windows="read",
    )
    rows = [
        [READINGS[k]] + [one(season(k, c, h, w)["either"]) for c, h, w in waves]
        for k in ALL_READINGS
    ]
    rows.append(
        ["Windows read"]
        + [one(season("two-line rule", c, h, w)["read"]) for c, h, w in waves]
    )
    out.append("TABLE 14\n" + table(
        ["Reading"] + [f"{short(c)}, {h}, {spaced(w)}" for c, h, w in waves], rows))  # fmt: skip

    # Tables 15 and 16 (row B7): a start chosen from the past alone
    rows, rule_rows = [], []
    for data, case in cases:
        for weeks in ("26+12", "16+8"):
            got = lambda sel, reading, windows: pick(  # noqa: E731
                b7,
                data=data,
                case=case,
                weeks=weeks,
                selection=sel,
                reading=reading,
                windows=windows,
            )
            month = "4 weeks against 4, sign"
            rows.append(
                [label(data, case), spaced(weeks)]
                + [
                    one(got(sel, month, "all")["stretches_without_a_start"])
                    for sel in (A, B)
                ]
                + [one(got(sel, month, "all")["better"]) for sel in (A, B, NOTE)]
            )
            rule_rows.append(
                [label(data, case), spaced(weeks)]
                + [
                    one(got(sel, rule, "read")[col])
                    for sel in (A, B)
                    for rule in (OUT, IN)
                    for col in ("better", "worse")
                ]
            )
    out.append("TABLE 15\n" + table(
        ["Series", "Weeks", "No start, (a)", "No start, (b)", "Better, (a)", "Better, (b)", "Better, worst of the record"],
        rows))  # fmt: skip
    out.append("TABLE 16\n" + table(
        ["Series", "Weeks"] + [f"({s}) left {w}, {v}" for s in "ab" for w in ("out", "in") for v in ("better", "worse")],
        rule_rows))  # fmt: skip

    # Table 17 (row B8): after the worst month, on the windows the rule reads
    rows = []
    for data, case in cases:
        for weeks in ("26+12", "16+8"):

            def got(rule, windows):
                return pick(
                    b8, data=data, case=case, weeks=weeks, rule=rule, windows=windows
                )

            show = (
                (lambda r: with_interval(r, "better"))
                if data != "simulated"
                else (lambda r: one(r["better"]))
            )
            rows.append(
                [label(data, case), spaced(weeks)]
                + [show(got(rule, windows)) for windows in ("it reads", "both read") for rule in (OUT, IN)]
                + [one(got(OUT, "it reads")["windows_share"]), one(got(IN, "it reads")["windows_share"]),
                   one(got(OUT, "both read")["windows_share"])]  # fmt: skip
            )
    out.append("TABLE 17\n" + table(
        ["Series", "Weeks", "Left out, windows it reads", "Left in, windows it reads", "Left out, windows both read",
         "Left in, windows both read", "Read, left out", "Read, left in", "Read by both"], rows))  # fmt: skip
    return out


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

    out += declared(t)
    (t / "paper_tables.md").write_text("\n\n".join(out) + "\n")
    print("\n\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1])
