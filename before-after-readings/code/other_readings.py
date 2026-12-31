"""Rows B4, B3 and B5 of the declaration of 30 December 2026 (DECLARATION_2026-12-30.md).

    uv run --no-project --with numpy python other_readings.py DATA OUT_DIR     (DATA = the folder fetch.sh filled)

- declared_b4.csv        B4: other charts, and regression, beside the note's three readings; simulated
                         series and the two public sets; with nothing changed and with a step of 1.5.
- declared_b3.csv        B3: every reading over steps of 0 to 3 standard deviations, at a setting moved
                         so that it claims a change in 5% of series with nothing changed, and at its own.
- declared_b3_steps.csv  B3: the settings found, how the 5% carried over, and the smallest step read
                         as better in 80% and in 50% of windows.
- declared_b5.csv        B5: a change that starts late, a change that fades, and a yearly season.

The readings are in readings.py, which also lists where the declaration left a choice and what was
done. Lower is better throughout. Seeds as declared: B4 16 (resampling of the public sets 23), B3 17
and 18, B5a 19, B5b 20. One generator a seed runs through the cases in the order of the loops below,
so no two cases share their draws.

Readings of the declaration that are specific to this program (fixed before the first run)
1. A simulated series is first-order autoregressive with normal innovations and unit variance, its
   first week drawn from the stationary distribution. A step of d lowers every week after by d.
2. The note's three readings are computed on simulated series by readings.py, which the tests show
   to give the readings of the note's own functions; on the public sets by the note's functions in
   study.py themselves, on the windows of Table 2 (`study.public_random`, same seed, same starts).
3. B4 and B5, "the windows the two-line rule reads": the windows that pass its screen. The step and
   the shapes change only weeks after, so the same windows are read with and without them.
4. B3, "nearest to 5%": with M windows read on the first set of series, the setting is put half way
   between the K-th and the (K+1)-th largest value of the quantity the reading compares with its
   setting, K being M / 20 rounded; exactly K windows then claim a change. That quantity is: for the
   two-line rule, the largest margin at which the count is still reached on either side; for the
   chart, the largest distance of a week after from the centre in mean moving ranges; for the
   cumulative sum and the weighted average, their largest value in sigma units (for the average, in
   units of sigma times the square root of lambda / (2 - lambda)); for a regression, the absolute t
   value, and the level of the test is the two-sided probability of the value found.
5. B3, steps and regressions. Adding a step at the start to the weeks after lowers the estimated
   change of level by exactly the step and leaves its standard error and the estimated correlation
   unchanged, because the step is a column of the model. The regressions are therefore fitted once
   a series and the estimate is shifted; test_readings.py checks the identity.
6. B3 summaries: the first step at which the share read as better reaches 80% (50%), by a straight
   line from the step before it; "over 3" if no step of the row reaches it.
7. B5a, the fading change: 1.5 times one half to the power (w - 1) / 4 in week w after the start,
   which gives the declaration's 0.45 in week 8 and 0.22 in week 12.
8. B5b, the season: a times the sine of 2 pi (t + p) / 52 is added to week t of the window, a being
   0.5 or 1.0 (the height is read as the amplitude of the wave: its distance from zero to peak) and
   p a whole-year phase drawn uniformly between 0 and 52 for each series.
9. Where a regression "does not converge" the window is no claim; the share of such windows is in the
   column not_converged, over the same windows as the rate beside it. "regression, reml" is the
   declared reading; "regression, reml, end value kept" is the other reading of the same sentence
   (readings.py, choice 3), given beside it wherever the first appears.
10. Public sets, windows the rule reads: a series with no window that the rule reads is left out of
   that average, as in the note's Table 2; the column `series` gives the number of series kept.
11. With no spread in the weeks before, sigma is zero and any distance from the centre lies beyond
   every limit; a week exactly on the centre is at distance zero. Only public windows can be so.
12. Rates are written with two decimals, and a reading "within the yardstick" is taken from those.

Companion code of Zharnikov (2026br); MIT licence.
"""

import csv
import sys
from functools import lru_cache
from pathlib import Path
from random import Random
from statistics import fmean

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import readings as rd  # noqa: E402
import study as st  # noqa: E402

PAR = st.PAR
N = 20_000
WEEKS = ((26, 12), (12, 8))
TWO_LINE, LIMITS, LIMITS_RUN = "two-line rule", "chart, limits", "chart, limits and run"
OLS, PRAIS, REML = "regression, ols", "regression, prais-winsten", "regression, reml"
REML_KEPT = "regression, reml, end value kept"
METHODS = {OLS: "ols", PRAIS: "prais-winsten", REML: "reml", REML_KEPT: "reml"}
READINGS = (
    TWO_LINE,
    LIMITS,
    LIMITS_RUN,
    "run alone",
    "run-chart rules",
    "cusum, h 4",
    "cusum, h 5",
    "ewma, lambda 0.2",
    "ewma, lambda 0.3",
    OLS,
    PRAIS,
    REML,
    REML_KEPT,
)
# B3: the reading that is moved, the own settings it is also read at, and what the setting is
MATCHED = {
    TWO_LINE: ((TWO_LINE,), "margin"),
    LIMITS: ((LIMITS,), "multiple of the mean moving range"),
    "cusum": (("cusum, h 4", "cusum, h 5"), "h"),
    "ewma, lambda 0.2": (("ewma, lambda 0.2",), "L"),
    "ewma, lambda 0.3": (("ewma, lambda 0.3",), "L"),
    OLS: ((OLS,), "level of the test"),
    REML: ((REML,), "level of the test"),
    REML_KEPT: ((REML_KEPT,), "level of the test"),
}
NOT_MOVED = (LIMITS_RUN, "run alone", "run-chart rules")
STEPS = tuple(0.25 * i for i in range(13))


def pct(x):
    return round(100 * x, 2)


def in_units(distance, unit):
    """distance / unit, with a distance of zero over a unit of zero counted as zero (reading 11 above)."""
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.nan_to_num(distance / unit, nan=0.0, posinf=np.inf, neginf=-np.inf)


def ar1(rng, n, length, rho):
    y = np.empty((n, length))
    y[:, 0] = rng.standard_normal(n)
    for t in range(1, length):
        y[:, t] = rho * y[:, t - 1] + (1 - rho * rho) ** 0.5 * rng.standard_normal(n)
    return y


def fit_all(before, after, methods=("ols", "prais-winsten", "reml")):
    y = np.concatenate((before, after), axis=1)
    return {m: rd.regression(y, before.shape[1], m) for m in methods}


def quantities(before, after, fits=None, step=0.0, own=True):
    """What each reading compares with its setting, on weeks after lowered by `step`.

    {read, stat: {name: (better, worse)}, fixed: {name: (better, worse)}, failed: {name: flags}}. A reading
    in `stat` claims "better" when its first quantity exceeds its setting and "worse" when the second does;
    a reading in `fixed` has a setting in whole numbers, or is one of the note's readings at its own setting.
    `fits`: regressions already fitted on the series without the step (reading 5 above).
    """
    after = after - step
    n = before.shape[1] + after.shape[1]
    two = rd.two_line(before, after, PAR)
    d, moving = rd.chart_distance(before, after)
    centre, sigma = rd.centre_sigma(before)
    c = after - centre[:, None]
    low, high = rd.cusum(c, k=0.5 * sigma)
    stat, fixed, failed = {}, {}, {}
    with np.errstate(divide="ignore", invalid="ignore"):
        stat[TWO_LINE] = two["gap_better"], two["gap_worse"]
        chart_d = in_units(d, moving)
        stat[LIMITS] = (-chart_d).max(axis=1), chart_d.max(axis=1)
        stat["cusum"] = in_units(low.max(axis=1), sigma), in_units(
            high.max(axis=1), sigma
        )
        for lam in (0.2, 0.3):
            e = in_units(rd.ewma(c, lam), sigma[:, None] * rd.ewma_unit(lam))
            stat[f"ewma, lambda {lam}"] = (-e).max(axis=1), e.max(axis=1)
        shift = (
            0.0 if fits is None else step
        )  # fitted here: the step is already in the weeks after
        fits = fit_all(before, after) if fits is None else fits
        for name, method in METHODS.items():
            if method not in fits:
                continue
            f = fits[method]
            ok = f["converged"] & ~f["at_end"] if name == REML else f["converged"]
            t = np.where(ok, (f["level"] - shift) / f["se"], np.nan)
            stat[name], failed[name] = (-t, t), ~ok
    if own:
        fixed[TWO_LINE] = two["better"], two["worse"]
        fixed[LIMITS] = rd.chart(before, after)
    fixed[LIMITS_RUN] = rd.chart(before, after, run=True)
    low8, high8 = rd.run_of_eight(c)
    fixed["run alone"] = low8.any(axis=1), high8.any(axis=1)
    fixed["run-chart rules"] = rd.run_chart(before, after)
    return {"read": two["read"], "stat": stat, "fixed": fixed, "failed": failed, "n": n}


@lru_cache(maxsize=None)
def own_settings(n):
    """{reading: (the quantity it compares, its own setting)} for a window of n weeks."""
    crit = rd.t_critical(n - 4)
    return {
        TWO_LINE: (TWO_LINE, PAR["margin"]),
        LIMITS: (LIMITS, 2.66),
        "cusum, h 4": ("cusum", 4.0),
        "cusum, h 5": ("cusum", 5.0),
        "ewma, lambda 0.2": ("ewma, lambda 0.2", 3.0),
        "ewma, lambda 0.3": ("ewma, lambda 0.3", 3.0),
        OLS: (OLS, crit),
        PRAIS: (PRAIS, crit),
        REML: (REML, crit),
        REML_KEPT: (REML_KEPT, crit),
    }


def claim(q, stat_name, setting):
    """(better, worse) of a reading in q["stat"] at the given setting."""
    better_q, worse_q = q["stat"][stat_name]
    with np.errstate(invalid="ignore"):
        better, worse = better_q > setting, worse_q > setting
    if stat_name == TWO_LINE:
        better = better & q["read"]
        worse = worse & q["read"] & ~better
    return better, worse


def own_claims(q):
    """{reading: (better, worse)} for every reading at its own setting, in the order of READINGS."""
    settings = own_settings(q["n"])
    return {
        name: (q["fixed"][name] if name in q["fixed"] else claim(q, *settings[name]))
        for name in READINGS
        if name in q["fixed"] or settings[name][0] in q["stat"]
    }


def simulated_rows(rows, lead, q, read, change, either_too=True):
    """One line a reading and a set of windows (all, read), with Wilson intervals."""
    for name, (better, worse) in own_claims(q).items():
        for label, keep in (("all", np.ones(len(read), bool)), ("read", read)):
            n = int(keep.sum())
            b, w, e = (
                better[keep].mean(),
                worse[keep].mean(),
                (better | worse)[keep].mean(),
            )
            fail = q["failed"].get(name)
            rows.append(
                [
                    *lead,
                    change,
                    name,
                    label,
                    n,
                    *(
                        (pct(e), *map(pct, st.wilson(e, n)))
                        if either_too
                        else ("", "", "")
                    ),
                    pct(b),
                    *map(pct, st.wilson(b, n)),
                    pct(w),
                    "" if fail is None else pct(fail[keep].mean()),
                    pct(read.mean()),
                ]
            )


HEAD = (
    "data,case,weeks,change,reading,windows,series,either,either_lo,either_hi,"
    "better,better_lo,better_hi,worse,not_converged,read"
)


def resampled(values, rng):
    """(rate, low, high) in percent over series, whole series resampled 500 times."""
    boot = sorted(fmean(rng.choices(values, k=len(values))) for _ in range(500))
    return pct(fmean(values)), pct(boot[12]), pct(boot[487])


# Row B4
def b4_simulated(rows):
    rng = np.random.default_rng(16)
    for rho in st.CORRELATIONS:
        for before, after in WEEKS:
            y = ar1(rng, N, before + after, rho)
            lead = ["simulated", f"correlation {rho}", f"{before}+{after}"]
            q = quantities(y[:, :before], y[:, before:])
            simulated_rows(rows, lead, q, q["read"], 0)
            if rho <= 0.2:
                moved = quantities(y[:, :before], y[:, before:] - 1.5)
                simulated_rows(rows, lead, moved, q["read"], 1.5, either_too=False)


def b4_public(rows, data):
    rng = Random(23)
    for name, series in st.public(data).items():
        for before, after in WEEKS:
            for change, windows in zip(
                (0, 1.5), st.public_random(series, before, after)
            ):
                keys = [t for t, w in windows.items() for _ in w]
                flat = [x for w in windows.values() for x in w]
                b = np.array([x[0] for x in flat], dtype=float)
                a = np.array([x[1] for x in flat], dtype=float)
                q = quantities(b, a, own=False)
                note = {
                    r: [st.RULES[r](list(x[0]), list(x[1]), False) for x in flat]
                    for r in (TWO_LINE, LIMITS, LIMITS_RUN)
                }
                for r, got in note.items():
                    q["fixed"][r] = (
                        np.array([g[0] for g in got]),
                        np.array([g[1] for g in got]),
                    )
                read = np.array([g[2] for g in note[TWO_LINE]])
                for reading, (better, worse) in own_claims(q).items():
                    fail = q["failed"].get(reading)
                    for label in ("all", "read"):
                        per = {}
                        for i, t in enumerate(keys):
                            if label == "all" or read[i]:
                                per.setdefault(t, []).append(
                                    (
                                        better[i],
                                        worse[i],
                                        better[i] or worse[i],
                                        fail[i] if fail is not None else 0,
                                    )
                                )
                        cols = [
                            [fmean(v[k] for v in p) for p in per.values()]
                            for k in range(4)
                        ]
                        rows.append(
                            [
                                name,
                                "",
                                f"{before}+{after}",
                                change,
                                reading,
                                label,
                                len(per),
                                *(
                                    resampled(cols[2], rng)
                                    if change == 0
                                    else ("", "", "")
                                ),
                                *resampled(cols[0], rng),
                                pct(fmean(cols[1])),
                                "" if fail is None else pct(fmean(cols[3])),
                                pct(read.mean()),
                            ]
                        )


# Row B3
def matched_setting(q, name):
    """The setting at which the reading claims a change in the number of read windows nearest to 5%."""
    better_q, worse_q = (v[q["read"]] for v in q["stat"][name])
    either = np.sort(np.fmax(better_q, worse_q))[::-1]
    either = either[~np.isnan(either)]
    k = round(0.05 * int(q["read"].sum()))
    return float((either[k - 1] + either[k]) / 2)


def step_reached(shares, target):
    """The first step at which the share reaches the target, by a straight line from the step before."""
    for j, s in enumerate(shares):
        if s >= target:
            if j == 0:
                return f"{STEPS[0]:.3f}"
            lo = shares[j - 1]
            return f"{STEPS[j - 1] + (target - lo) / (s - lo) * (STEPS[j] - STEPS[j - 1]):.3f}"
    return "over 3"


def b3(curves, summary):
    set_rng, read_rng = np.random.default_rng(17), np.random.default_rng(18)
    for rho in (0, 0.2, 0.5):
        for before, after in WEEKS:
            n, lead = before + after, [f"correlation {rho}", f"{before}+{after}"]
            first = ar1(set_rng, 2 * N, n, rho)
            q1 = quantities(
                first[:, :before],
                first[:, before:],
                fit_all(first[:, :before], first[:, before:], ("ols", "reml")),
            )
            settings = {name: matched_setting(q1, name) for name in MATCHED}
            second = ar1(read_rng, N, n, rho)
            fits = fit_all(second[:, :before], second[:, before:], ("ols", "reml"))
            read = rd.two_line(second[:, :before], second[:, before:], PAR)["read"]
            m = int(read.sum())
            got = {}  # (reading, kind, setting) -> [(better, either) for each step]
            for step in STEPS:
                q = quantities(second[:, :before], second[:, before:], fits, step)
                own = own_claims(q)
                for name, (own_names, _) in MATCHED.items():
                    b, w = claim(q, name, settings[name])
                    got.setdefault((name, "matched", settings[name]), []).append(
                        (b, b | w)
                    )
                    for o in own_names:
                        key = (o, "own", float(own_settings(n)[o][1]))
                        got.setdefault(key, []).append(
                            (own[o][0], own[o][0] | own[o][1])
                        )
                for o in NOT_MOVED:
                    got.setdefault((o, "own", ""), []).append(
                        (own[o][0], own[o][0] | own[o][1])
                    )
            for (name, kind, setting), by_step in got.items():
                what = MATCHED[name][1] if kind == "matched" else ""
                level = ""
                if isinstance(setting, float) and name in (OLS, REML, REML_KEPT):
                    level = f"{rd.t_two_sided_p([setting], n - 4)[0]:.4f}"
                shares = [float(b[read].mean()) for b, _ in by_step]
                at_zero = float(by_step[0][1][read].mean())
                for step, share in zip(STEPS, shares):
                    curves.append(
                        [
                            *lead,
                            name,
                            kind,
                            f"{step:.2f}",
                            m,
                            pct(share),
                            *map(pct, st.wilson(share, m)),
                        ]
                    )
                summary.append(
                    [
                        *lead,
                        name,
                        kind,
                        what,
                        f"{setting:.4f}" if isinstance(setting, float) else setting,
                        level,
                        int(q1["read"].sum()),
                        m,
                        pct(read.mean()),
                        pct(at_zero),
                        *map(pct, st.wilson(at_zero, m)),
                        (
                            ("outside 4 to 6" if not 0.04 <= at_zero <= 0.06 else "")
                            if kind == "matched"
                            else ""
                        ),
                        step_reached(shares, 0.8),
                        step_reached(shares, 0.5),
                    ]
                )


# Row B5
def late(after):
    return np.where(np.arange(after) < 4, 0.0, 1.5)


def fading(after):
    return 1.5 * 0.5 ** (np.arange(after) / 4)


def b5(rows):
    rng = np.random.default_rng(19)
    for rho in (0, 0.2):
        for before, after in WEEKS:
            y = ar1(rng, N, before + after, rho)
            lead = ["B5a", f"correlation {rho}", "", f"{before}+{after}"]
            shapes = {
                "no change": np.zeros(after),
                "step": np.full(after, 1.5),
                "late step": late(after),
                "fading change": fading(after),
            }
            for shape, size in shapes.items():
                q = quantities(y[:, :before], y[:, before:] - size)
                simulated_rows(
                    rows, lead, q, q["read"], shape, either_too=shape == "no change"
                )
    rng = np.random.default_rng(20)
    for rho in (0, 0.2):
        for height in (0.5, 1.0):
            for before, after in WEEKS:
                n = before + after
                y = ar1(rng, N, n, rho)
                phase = rng.uniform(0, 52, (N, 1))
                y = y + height * np.sin(2 * np.pi * (np.arange(n) + phase) / 52)
                lead = ["B5b", f"correlation {rho}", height, f"{before}+{after}"]
                q = quantities(y[:, :before], y[:, before:])
                simulated_rows(rows, lead, q, q["read"], "no change")
                moved = quantities(y[:, :before], y[:, before:] - 1.5)
                simulated_rows(rows, lead, moved, q["read"], "step", either_too=False)


def write(path, header, rows):
    with open(path, "w") as f:
        c = csv.writer(f, lineterminator="\n")
        c.writerow(header.split(","))
        c.writerows(rows)
    print(path.name, len(rows), "lines")


def main(data, out_dir):
    out = Path(out_dir)
    rows = []
    b4_simulated(rows)
    b4_public(rows, data)
    write(out / "declared_b4.csv", HEAD, rows)
    curves, summary = [], []
    b3(curves, summary)
    write(
        out / "declared_b3.csv",
        "case,weeks,reading,setting,step,series,better,better_lo,better_hi",
        curves,
    )
    write(
        out / "declared_b3_steps.csv",
        "case,weeks,reading,setting,what_is_moved,value,test_level,series_set_on,series_read_on,read,"
        "either_at_step_0,either_lo,either_hi,mark,step_read_better_in_80,step_read_better_in_50",
        summary,
    )
    rows = []
    b5(rows)
    write(
        out / "declared_b5.csv",
        HEAD.replace("data,case,weeks,change", "part,case,season_height,weeks,change"),
        rows,
    )


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
