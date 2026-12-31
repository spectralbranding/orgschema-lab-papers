"""The tests the declaration of 30 December 2026 asks for before row B4 is run: run lengths with nothing changed.

    uv run --no-project --with numpy python run_lengths.py OUT_DIR      (about one minute; no data needed)

The chart readings of readings.py are run with the centre and sigma known, on independent normal
values, and the average number of values up to the first signal is set beside the published figure:

- 370.40 for a point beyond three sigma, 152.73 with eight in a row on one side added, and 91.75 with
  the four Western Electric rules: Champ and Woodall (1987, doi:10.1080/00401706.1987.10488266),
  Table 1, in-control column; the rules are defined on their p. 394.
- 336 and 930 for a one-sided cumulative-sum chart with k = 0.5 and h = 4 and h = 5: NIST/SEMATECH
  e-Handbook of Statistical Methods, section 6.3.2.3.1.

A figure passes when the estimate lies within three standard errors of the published value, plus half
a unit of its last printed digit. Writes OUT_DIR/declared_run_lengths.csv and exits with status 1 if
any figure fails. No published figure of this kind was read for the exponentially weighted chart or
for the regressions; they rest on the second program (check_declared.py).

Seed 25. Companion code of Zharnikov (2026br); MIT licence.
"""

import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import readings as rd  # noqa: E402

RUNS = 400_000
CHAMP = "Champ and Woodall 1987, Table 1"
NIST = "NIST/SEMATECH handbook 6.3.2.3.1"
PUBLISHED = (
    ("chart, limits", "shewhart", {"run": False, "zones": False}, 370.40, 0.005, CHAMP),
    (
        "chart, limits and run",
        "shewhart",
        {"run": True, "zones": False},
        152.73,
        0.005,
        CHAMP,
    ),
    ("chart, all four", "shewhart", {"run": True, "zones": True}, 91.75, 0.005, CHAMP),
    ("cusum one-sided, k 0.5, h 4", "cusum", {"h": 4.0}, 336.0, 0.5, NIST),
    ("cusum one-sided, k 0.5, h 5", "cusum", {"h": 5.0}, 930.0, 0.5, NIST),
)


def shewhart_run_lengths(rng, runs, run, zones, expected):
    """The number of values up to and including the first signal on either side, for `runs` sequences."""
    horizon, out = int(25 * expected), []
    for start in range(0, runs, 2000):
        z = rng.standard_normal((min(2000, runs - start), horizon))
        low, high = rd.shewhart(z, run=run, zones=zones)
        hit = low | high
        if not hit.any(axis=1).all():
            raise RuntimeError("a sequence gave no signal within the horizon")
        out.append(hit.argmax(axis=1) + 1)
    return np.concatenate(out)


def cusum_run_lengths(rng, runs, h):
    """The number of values up to and including the first one at which the upper sum exceeds h."""
    block, lengths = 500, np.zeros(runs, dtype=np.int64)
    active, state, done = np.arange(runs), np.zeros((runs, 2)), 0
    while active.size:
        z = rng.standard_normal((active.size, block))
        low, high = rd.cusum(z, k=0.5, start=(state[:, 0], state[:, 1]))
        hit = high > h
        signalled = hit.any(axis=1)
        lengths[active[signalled]] = done + hit[signalled].argmax(axis=1) + 1
        keep = ~signalled
        active, state = active[keep], np.column_stack((low[keep, -1], high[keep, -1]))
        done += block
    return lengths


def estimate(name, runs=RUNS):
    """(estimate, standard error, published, allowance, source, runs) for one published figure."""
    index = [p[0] for p in PUBLISHED].index(name)
    _, kind, settings, published, rounding, source = PUBLISHED[index]
    rng = np.random.default_rng([25, index])
    if kind == "shewhart":
        lengths = shewhart_run_lengths(rng, runs, expected=published, **settings)
    else:
        lengths = cusum_run_lengths(rng, runs, **settings)
    se = lengths.std(ddof=1) / runs**0.5
    return lengths.mean(), se, published, 3 * se + rounding, source, runs


def main(out_dir):
    failed = False
    with open(Path(out_dir) / "declared_run_lengths.csv", "w") as f:
        c = csv.writer(f, lineterminator="\n")
        c.writerow(
            "reading,published,source,runs,estimate,standard_error,allowed_distance,within".split(
                ","
            )
        )
        for name, *_ in PUBLISHED:
            got, se, published, allowed, source, runs = estimate(name)
            within = abs(got - published) <= allowed
            failed |= not within
            c.writerow(
                [
                    name,
                    published,
                    source,
                    runs,
                    f"{got:.2f}",
                    f"{se:.2f}",
                    f"{allowed:.2f}",
                    "yes" if within else "NO",
                ]
            )
            print(
                f"{name}: {got:.2f} (standard error {se:.2f}) against {published} published;"
                f" {'within' if within else 'OUTSIDE'} {allowed:.2f}"
            )
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main(sys.argv[1])
