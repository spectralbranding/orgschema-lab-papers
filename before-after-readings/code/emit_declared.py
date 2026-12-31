"""Write the rows of the declaration of 30 December 2026 as Markdown tables, from the result files.

    python3 -I emit_declared.py TABLES_DIR      (reads the declared_*.csv files there, writes declared_tables.md)

Computes no rate: every cell is a value of a result file, rounded to one decimal. It does three things
the declaration fixed beforehand: it prints in bold a rate above the yardstick of 10% (taken from the
two-decimal figure of the file); for row B3 it lists, within a case, the readings whose 80% step is
lower than another's by more than 0.25; and for row B7 it sets the rate of four weeks against four
beside 50% and beside the note's selection. A table for a row whose result file is absent is left out
and named at the end. Standard library only. Companion code of Zharnikov (2026br); MIT licence.
"""

import csv
import sys
from pathlib import Path

CITY, SALES = "New York requests, share closed in 7 days", "Sales, items a week"
NAMES = {CITY: "City requests", SALES: "Product sales"}
CHARTS = (
    "two-line rule",
    "chart, limits",
    "chart, limits and run",
    "run alone",
    "run-chart rules",
    "cusum, h 4",
    "cusum, h 5",
    "ewma, lambda 0.2",
    "ewma, lambda 0.3",
)
REGRESSIONS = (
    "regression, ols",
    "regression, prais-winsten",
    "regression, reml",
    "regression, reml, end value kept",
)
SHORT = {
    "two-line rule": "Two-line rule",
    "chart, limits": "Chart, limits",
    "chart, limits and run": "Chart, limits and run",
    "run alone": "Run alone",
    "run-chart rules": "Run-chart rules",
    "cusum, h 4": "Cusum, h = 4",
    "cusum, h 5": "Cusum, h = 5",
    "cusum": "Cusum",
    "ewma, lambda 0.2": "Weighted, λ = 0.2",
    "ewma, lambda 0.3": "Weighted, λ = 0.3",
    "regression, ols": "Regression, OLS",
    "regression, prais-winsten": "Regression, Prais–Winsten",
    "regression, reml": "Regression, REML",
    "regression, reml, end value kept": "Regression, REML, end value kept",
}


def load(path):
    return list(csv.DictReader(open(path))) if path.exists() else None


def label(data, case):
    if data in NAMES:
        return NAMES[data]
    r = case.split()[1]
    return "Simulated, r = " + ("0" if r == "0" else r.lstrip("0"))


def one(x):
    return f"{float(x):.1f}"


def rate(r, col, yardstick=False, interval=None):
    """A cell: the rate to one decimal; bold when over 10 and the row has a yardstick; [interval] for public sets."""
    if r is None or r[col] == "":
        return ""
    text = one(r[col])
    if yardstick and float(r[col]) > 10:
        text = f"**{text}**"
    if interval if interval is not None else r.get("data") in NAMES:
        text += f" [{one(r[col + '_lo'])}, {one(r[col + '_hi'])}]"
    return text


def table(title, header, rows, notes):
    caption = "**" + title.replace(".** **", ".** ")
    out = [caption, "", "| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out + ["", f"*Notes*: {notes}", ""])


def find(rows, **want):
    return next((r for r in rows if all(r[k] == str(v) for k, v in want.items())), None)


def run_lengths(t):
    rows = load(t / "declared_run_lengths.csv")
    if rows is None:
        return None
    body = [
        [
            r["reading"],
            r["published"],
            r["source"],
            r["estimate"],
            r["standard_error"],
            r["within"],
        ]
        for r in rows
    ]
    return table(
        "Table D1.** **Run Lengths With Nothing Changed, Centre and Sigma Known, Beside the Published Figures.",
        [
            "Reading",
            "Published",
            "Source",
            "Estimate",
            "Standard error",
            "Within three standard errors",
        ],
        body,
        f"Average number of independent normal values up to the first signal; {rows[0]['runs']} runs a line, "
        "seed 25 (`run_lengths.py`).",
    )


def check(t):
    rows = load(t / "declared_check.csv")
    if rows is None:
        return None
    marked = [r for r in rows if r["note"]]
    body = [
        [
            r["row"],
            label("simulated", r["case"]),
            r["weeks"],
            r["reading"],
            r["windows"],
            r["change"],
            r["week"],
            r["quantity"],
            f"{r['first']} [{r['first_lo']}, {r['first_hi']}]" if r["first"] else "",
            (
                f"{r['second']} [{r['second_lo']}, {r['second_hi']}]"
                if r["second"]
                else ""
            ),
            r["note"],
        ]
        for r in marked
    ]
    return table(
        "Table D2.** **Rates on Which the First and the Second Program Disagree Beyond Their Intervals.",
        [
            "Row",
            "Series",
            "Weeks",
            "Reading",
            "Windows",
            "Step",
            "Week",
            "Rate",
            "First program",
            "Second program",
            "",
        ],
        body or [["none"] + [""] * 10],
        f"{len(rows)} rates are given by both programs (`declared_check.csv`); {len(marked)} are marked. Two rates "
        "disagree when their 95% Wilson intervals do not overlap. First program: 20,000 series a case; "
        "second: 40,000, another seed.",
    )


def b2(t):
    rows = load(t / "declared_b2.csv")
    if rows is None:
        return None
    cases = list(dict.fromkeys((r["data"], r["case"], r["weeks"]) for r in rows))
    out = []
    for number, subset, text in (
        ("D3", "read", "on the Windows the Two-Line Rule Reads"),
        ("D4", "all", "Over All Windows"),
    ):
        body = []
        for data, case, weeks in cases:
            cells = [label(data, case), weeks]
            for reading in ("two-line rule, repeated", "two-line rule, single"):
                for week in (8, 12, 18, 26):
                    r = find(
                        rows,
                        data=data,
                        case=case,
                        weeks=weeks,
                        reading=reading,
                        windows=subset,
                        week=week,
                    )
                    cells.append(rate(r, "either", yardstick=True, interval=False))
            body.append(cells)
        out.append(
            table(
                f"Table {number}.** **A Claim by Week 8, 12, 18 and 26 When the Rule Is Read Every Week, Beside a "
                f"Single Reading at That Week, {text}.",
                ["Series", "Weeks"]
                + [f"By week {w}" for w in (8, 12, 18, 26)]
                + [f"Single, week {w}" for w in (8, 12, 18, 26)],
                body,
                "Percentage of series with a claim in either direction, nothing changed; weeks are before + the 26 "
                "weeks after that are read one by one. Bold: above 10%. Intervals, and the share read as better "
                "alone, are in `declared_b2.csv`.",
            )
        )
    body = []
    for data, case, weeks in cases:
        cells = [label(data, case), weeks]
        for reading in ("chart, limits", "chart, limits and run"):
            for week in (8, 12, 18, 26):
                r = find(
                    rows,
                    data=data,
                    case=case,
                    weeks=weeks,
                    reading=reading,
                    windows="all",
                    week=week,
                )
                cells.append(rate(r, "either", interval=False))
        body.append(cells)
    out.append(
        table(
            "Table D5.** **The Two Chart Readings at the Same Four Weeks, for Reference.",
            ["Series", "Weeks"]
            + [f"Limits, week {w}" for w in (8, 12, 18, 26)]
            + [f"Limits and run, week {w}" for w in (8, 12, 18, 26)],
            body,
            "Percentage of series with a signal in either direction among the weeks after so far, all windows.",
        )
    )
    return "\n".join(out)


def wide(rows, leads, lead_names, readings, col, windows, yardstick, **fixed):
    """One line a case, one column a reading."""
    body = []
    for lead in leads:
        cells = list(lead_names(lead))
        for reading in readings:
            r = find(rows, reading=reading, windows=windows, **lead, **fixed)
            cells.append(rate(r, col, yardstick=yardstick))
        body.append(cells)
    return body


def b4(t):
    rows = load(t / "declared_b4.csv")
    if rows is None:
        return None
    leads = [
        dict(zip(("data", "case", "weeks"), k))
        for k in dict.fromkeys((r["data"], r["case"], r["weeks"]) for r in rows)
    ]
    stepped = [lead for lead in leads if find(rows, change="1.5", **lead) is not None]

    def names(lead):
        return label(lead["data"], lead["case"]), lead["weeks"]

    out, number = [], 6
    for change, col, what, which in (
        (
            "0",
            "either",
            "With Nothing Changed, the Rate of Claims in Either Direction",
            leads,
        ),
        (
            "1.5",
            "better",
            "A Step of 1.5 to the Better, the Share Read as Better",
            stepped,
        ),
    ):
        for windows, where in (
            ("read", "on the Windows the Two-Line Rule Reads"),
            ("all", "Over All Windows"),
        ):
            for group, group_name in ((CHARTS, "Charts"), (REGRESSIONS, "Regressions")):
                out.append(
                    table(
                        f"Table D{number}.** **{what}, {where}: {group_name}.",
                        ["Series", "Weeks"] + [SHORT[g] for g in group],
                        wide(
                            rows,
                            which,
                            names,
                            group,
                            col,
                            windows,
                            change == "0",
                            change=change,
                        ),
                        (
                            "Bold: above 10%. "
                            if change == "0"
                            else "Each reading at its own false-claim rate. "
                        )
                        + "Percentage of windows; public sets with [95% interval, whole series resampled]. "
                        "`declared_b4.csv` has the other columns.",
                    )
                )
                number += 1
    body = []
    for lead in leads:
        cells = list(names(lead))
        for windows in ("read", "all"):
            for reading in REGRESSIONS:
                r = find(rows, reading=reading, windows=windows, change="0", **lead)
                cells.append(one(r["not_converged"]))
        body.append(cells)
    out.append(
        table(
            f"Table D{number}.** **Windows on Which a Regression Did Not Converge.",
            ["Series", "Weeks"]
            + [SHORT[g] + ", read" for g in REGRESSIONS]
            + [SHORT[g] + ", all" for g in REGRESSIONS],
            body,
            "Percentage of windows, nothing changed. Such a window counts as no claim.",
        )
    )
    return "\n".join(out)


def b3(t):
    rows = load(t / "declared_b3_steps.csv")
    if rows is None:
        return None
    out, body = [], []
    for r in rows:
        body.append(
            [
                label("simulated", r["case"]),
                r["weeks"],
                SHORT[r["reading"]],
                r["setting"],
                r["what_is_moved"],
                r["value"],
                r["test_level"],
                one(r["either_at_step_0"]),
                r["mark"],
                r["step_read_better_in_80"],
                r["step_read_better_in_50"],
            ]
        )
    out.append(
        table(
            "Table D15.** **Each Reading Set to Claim a Change in 5% of Series With Nothing Changed, and at Its Own "
            "Setting: the Smallest Step Read as Better in 80% and in 50% of Windows.",
            [
                "Series",
                "Weeks",
                "Reading",
                "Setting",
                "What is moved",
                "Value",
                "Level of the test",
                "Claims at step 0",
                "Mark",
                "80% step",
                "50% step",
            ],
            body,
            "Steps in standard deviations, by a straight line between neighbouring steps of 0.25. Settings found on "
            "40,000 series and read on 20,000 others, on the windows the two-line rule reads. Mark: the rate at "
            "step 0 on the second set is outside 4% to 6%. The curves are in `declared_b3.csv`.",
        )
    )
    body = []
    for case, weeks in dict.fromkeys((r["case"], r["weeks"]) for r in rows):
        matched = [
            r
            for r in rows
            if (r["case"], r["weeks"], r["setting"]) == (case, weeks, "matched")
        ]
        for a in matched:
            if a["step_read_better_in_80"] == "over 3":
                smaller, open_ = [], []
            else:
                x = float(a["step_read_better_in_80"])
                smaller = [
                    SHORT[b["reading"]]
                    for b in matched
                    if b["step_read_better_in_80"] != "over 3"
                    and float(b["step_read_better_in_80"]) - x > 0.25
                ]
                smaller += [
                    SHORT[b["reading"]]
                    for b in matched
                    if b["step_read_better_in_80"] == "over 3" and x < 2.75
                ]
                open_ = [
                    SHORT[b["reading"]]
                    for b in matched
                    if b["step_read_better_in_80"] == "over 3" and x >= 2.75
                ]
            body.append(
                [
                    label("simulated", case),
                    weeks,
                    SHORT[a["reading"]],
                    a["step_read_better_in_80"],
                    "; ".join(smaller) or "none",
                    "; ".join(open_),
                ]
            )
    out.append(
        table(
            "Table D16.** **Within a Case, Which Reading Finds Smaller Steps Than Which, at Equal False-Claim Rates.",
            [
                "Series",
                "Weeks",
                "Reading",
                "80% step",
                "Finds smaller steps than",
                "Cannot be settled",
            ],
            body,
            "A reading finds smaller steps than another only where its 80% step is lower by more than 0.25; every "
            "pair not listed is not separated. A step of 2.75 or more against one over 3 cannot be settled. No "
            "ranking across cases.",
        )
    )
    return "\n".join(out)


def b5(t):
    rows = load(t / "declared_b5.csv")
    if rows is None:
        return None
    out, number = [], 17
    for part, lead_cols, title in (
        (
            "B5a",
            ("case", "weeks", "change"),
            "A Late Step and a Fading Change Beside a Step",
        ),
        ("B5b", ("case", "season_height", "weeks", "change"), "A Yearly Season"),
    ):
        mine = [r for r in rows if r["part"] == part]
        leads = [
            dict(zip(lead_cols, k))
            for k in dict.fromkeys(tuple(r[c] for c in lead_cols) for r in mine)
        ]

        def names(lead):
            return [label("simulated", lead["case"])] + [lead[c] for c in lead_cols[1:]]

        head = ["Series"] + (["Height"] if part == "B5b" else []) + ["Weeks", "Change"]
        for windows, where in (
            ("read", "Windows the Two-Line Rule Reads"),
            ("all", "All Windows"),
        ):
            for group, group_name in ((CHARTS, "Charts"), (REGRESSIONS, "Regressions")):
                body = []
                for lead in leads:
                    cells = names(lead)
                    for reading in group:
                        r = find(mine, reading=reading, windows=windows, **lead)
                        if lead["change"] == "no change":
                            cells.append(
                                rate(r, "either", yardstick=True, interval=False)
                            )
                        else:
                            cells.append(rate(r, "better", interval=False))
                    body.append(cells)
                out.append(
                    table(
                        f"Table D{number}.** **{title}, {where}: {group_name}.",
                        head + [SHORT[g] for g in group],
                        body,
                        'Lines "no change": percentage of windows with a claim in either direction (bold: above '
                        "10%). Other lines: percentage read as better, each reading at its own false-claim rate."
                        + (
                            " The share read is in the column `read` of `declared_b5.csv`."
                            if part == "B5b"
                            else ""
                        ),
                    )
                )
                number += 1
    body = []
    for k in dict.fromkeys(
        (r["case"], r["season_height"], r["weeks"]) for r in rows if r["part"] == "B5b"
    ):
        r = find(
            rows,
            part="B5b",
            case=k[0],
            season_height=k[1],
            weeks=k[2],
            change="no change",
            windows="all",
        )
        body.append([label("simulated", k[0]), k[1], k[2], one(r["read"])])
    out.append(
        table(
            f"Table D{number}.** **The Share of Seasonal Series the Two-Line Rule Reads.",
            ["Series", "Height", "Weeks", "Windows it reads"],
            body,
            "Percentage of 20,000 series. Without a season the note's Table 8 has 97.3 and 96.7 at r = 0.",
        )
    )
    return "\n".join(out)


def b7(t):
    rows = load(t / "declared_b7.csv")
    if rows is None:
        return None
    leads = list(
        dict.fromkeys((r["data"], r["case"], r["weeks"], r["selection"]) for r in rows)
    )
    readings = list(dict.fromkeys(r["reading"] for r in rows))
    out, body = [], []
    for data, case, weeks, selection in leads:
        cells = [label(data, case), weeks, selection]
        first = find(
            rows, data=data, case=case, weeks=weeks, selection=selection, windows="all"
        )
        cells.append(one(first["stretches_without_a_start"]))
        for reading in readings:
            r = find(
                rows,
                data=data,
                case=case,
                weeks=weeks,
                selection=selection,
                reading=reading,
                windows="all",
            )
            cells.append(rate(r, "better", yardstick=not reading.endswith("sign")))
        body.append(cells)
    out.append(
        table(
            'Table D26.** **A Start Chosen From the Past Alone: the Rate of "Better" With Nothing Changed.',
            ["Series", "Weeks", "Selection", "Stretches with no start"] + readings,
            body,
            "Percentage of windows read as better; all windows that have a start, a refusal of the two-line rule "
            "counted as no claim. Bold: above 10% (not applied to the two sign readings). `declared_b7.csv` has "
            '"worse", the intervals of simulated rows and the comparison with the note\'s files.',
        )
    )
    body = []
    for data, case, weeks, selection in leads:
        cells = [label(data, case), weeks, selection]
        for reading in readings:
            r = find(
                rows,
                data=data,
                case=case,
                weeks=weeks,
                selection=selection,
                reading=reading,
                windows="read",
            )
            if r is not None:
                cells += [
                    one(r["read"]),
                    rate(r, "better", yardstick=True),
                    rate(r, "worse"),
                ]
        body.append(cells)
    out.append(
        table(
            "Table D27.** **The Two-Line Rule Under Each Selection, on the Windows It Reads.",
            [
                "Series",
                "Weeks",
                "Selection",
                "Left out: windows read",
                "Left out: better",
                "Left out: worse",
                "Left in: windows read",
                "Left in: better",
                "Left in: worse",
            ],
            body,
            "Percentages. Bold: above 10%.",
        )
    )
    body = []
    month = readings[0]
    for data, case, weeks in dict.fromkeys(k[:3] for k in leads):
        got = {
            k[3]: find(
                rows,
                data=data,
                case=case,
                weeks=weeks,
                selection=k[3],
                reading=month,
                windows="all",
            )
            for k in leads
            if k[:3] == (data, case, weeks)
        }
        note = float(list(got.values())[2]["better"])
        cells = [label(data, case), weeks]
        for selection in list(got)[:2]:
            x = float(got[selection]["better"])
            cells += [one(x), "yes" if x > 50 else "NO", "yes" if x < note else "NO"]
        body.append(cells + [one(note)])
    out.append(
        table(
            "Table D28.** **Four Weeks Against Four: the Two Expectations Stated Beforehand.",
            [
                "Series",
                "Weeks",
                "(a) better",
                "(a) above 50%",
                "(a) below the note's selection",
                "(b) better",
                "(b) above 50%",
                "(b) below the note's selection",
                "The note's selection",
            ],
            body,
            "(a) the worst month so far; (b) a month over a threshold. The declaration states the expectations for "
            "every correlation; the public rows are given for completeness.",
        )
    )
    public = [r for r in rows if r["equals_note"]]
    differ = [r for r in public if r["equals_note"] != "yes"]
    out.append(
        f"For the note's selection on the public sets, {len(public)} lines are compared with `rates.csv` and "
        f"`added_r1.csv`; {len(public) - len(differ)} are equal and {len(differ)} differ.\n"
    )
    return "\n".join(out)


def b8(t):
    rows = load(t / "declared_b8.csv")
    if rows is None:
        return None
    body = []
    for data, case, weeks in dict.fromkeys(
        (r["data"], r["case"], r["weeks"]) for r in rows
    ):
        cells = [label(data, case), weeks]
        got = {
            (r["rule"], r["windows"]): r
            for r in rows
            if (r["data"], r["case"], r["weeks"]) == (data, case, weeks)
        }
        out_name, in_name = dict.fromkeys(k[0] for k in got)
        for name, windows in (
            (out_name, "it reads"),
            (in_name, "it reads"),
            (out_name, "both read"),
            (in_name, "both read"),
        ):
            cells.append(rate(got[name, windows], "better", yardstick=True))
        cells += [
            one(got[out_name, "it reads"]["windows_share"]),
            one(got[in_name, "it reads"]["windows_share"]),
            one(got[out_name, "both read"]["windows_share"]),
            got[out_name, "it reads"]["series_left_out"]
            + " / "
            + got[in_name, "it reads"]["series_left_out"],
        ]
        body.append(cells)
    return table(
        "Table D29.** **After the Worst Month, the Two-Line Rule on the Windows It Reads.",
        [
            "Series",
            "Weeks",
            "Left out, windows it reads",
            "Left in, windows it reads",
            "Left out, windows both read",
            "Left in, windows both read",
            "Read, left out",
            "Read, left in",
            "Read by both",
            "Series with no window read (out / in)",
        ],
        body,
        "Percentage of windows read as better with nothing changed, start after the worst four weeks (the windows of "
        "the note's Table 5). Bold: above 10%. Public sets: averaged within a series over its readable windows, "
        "[95% interval, whole series resampled].",
    )


def main(tables):
    t = Path(tables)
    parts = (
        ("the tests before the run", run_lengths),
        ("the comparison of the two programs", check),
        ("B2", b2),
        ("B4", b4),
        ("B3", b3),
        ("B5", b5),
        ("B7", b7),
        ("B8", b8),
    )
    out, absent = [], []
    for name, make in parts:
        text = make(t)
        if text is None:
            absent.append(name)
        else:
            out.append(text)
    if absent:
        out.append("No result file was found for: " + ", ".join(absent) + ".\n")
    (t / "declared_tables.md").write_text("\n".join(out))
    print(
        "declared_tables.md:",
        len(out),
        "parts;",
        "absent:",
        ", ".join(absent) or "none",
    )


if __name__ == "__main__":
    main(sys.argv[1])
