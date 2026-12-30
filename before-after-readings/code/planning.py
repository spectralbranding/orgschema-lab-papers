"""The planning table: the smallest steady change the two-line rule finds 8 times in 10.

    python3 -I planning.py OUT_DIR          (under a minute; no data needed)

For 12, 26 and 52 weeks before and every wait from 8 to 26 weeks, in ordinary spreads of the weeks
before, on simulated series whose neighbouring weeks are correlated by `carry_over_assumed` (0.2).
Writes OUT_DIR/planning.csv. The seed is fixed inside two_line_rule.sizes. Standard library only.
Companion code of Zharnikov (2026br); MIT licence.
"""

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import two_line_rule as ws  # noqa: E402

PAR = json.loads((Path(__file__).resolve().parent / "parameters.json").read_text())


def main(out_dir):
    with open(Path(out_dir) / "planning.csv", "w") as f:
        c = csv.writer(f, lineterminator="\n")
        c.writerow(
            [
                "weeks_before",
                "weeks_after",
                "needed_of_weeks_after",
                "smallest_change_spreads",
            ]
        )
        for weeks in (12, 26, 52):
            unit = ws.sizes(
                weeks,
                0,
                PAR["weeks_after"],
                PAR["wait_at_most"],
                PAR["margin"],
                PAR["chance_at_most"],
                PAR["carry_over_assumed"],
                PAR["carry_over_at_most"],
                PAR["found_share"],
            )
            for n, x in unit.items():
                c.writerow([weeks, n, ws.needed(n, PAR["chance_at_most"]), f"{x:.2f}"])
            print(
                weeks,
                "weeks before:",
                {n: f"{unit[n]:.1f}" for n in (8, 12, 13, 18, 26)},
            )


if __name__ == "__main__":
    main(sys.argv[1])
