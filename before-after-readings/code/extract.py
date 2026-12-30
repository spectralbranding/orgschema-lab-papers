"""Write the fixed weekly extract of the New York City service requests that the paper's figures were run on.

    python3 -I extract.py DATA OUT_DIR      (DATA = the folder fetch.sh filled)

The city's file is live: closing dates can be corrected later, so a new download may differ a little.
OUT_DIR/nyc_weekly.csv holds, for every request type and each of the 104 weeks from 2023-01-02, the
number of requests created (n) and the number of those closed within 7 days (k), as downloaded on the
date in the paper. study.py reads it in place of the daily files when it is in DATA. The request types
keep the order in which the daily files first name them, because the figures depend on that order.
Source: NYC Open Data, 311 Service Requests from 2020 to Present (erm2-nwe9). Standard library only.
Companion code of Zharnikov (2026br); MIT licence.
"""

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import study  # noqa: E402


def main(data, out_dir):
    if (Path(data) / "nyc_weekly.csv").exists():
        sys.exit(
            "DATA already holds nyc_weekly.csv; point DATA at the folder with the daily files"
        )
    n, k = study.city_counts(data)
    with open(Path(out_dir) / "nyc_weekly.csv", "w") as f:
        c = csv.writer(f, lineterminator="\n")
        c.writerow(["complaint_type", "week", "n", "k"])
        for (
            t
        ) in (
            n
        ):  # the order of first appearance: study.py draws its starts series by series in this order
            for w in range(104):
                if n[t][w]:
                    c.writerow([t, w, n[t][w], k[t][w]])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
