"""A second program for the simulated rows B2 and B4 of the declaration of 30 December 2026.

    uv run --no-project --with numpy --with scipy python check_declared.py OUT_DIR

Written apart from the first programs of those rows, from the text of DECLARATION_2026-12-30.md
alone, with other code (numpy, vectorised over series) and another seed (20261231), so that an
error in either reading of the declaration would show as a disagreement. 40,000 series a case.
Lower is better throughout. It writes OUT_DIR/check_declared.csv and needs no data files. The
environment variable CHECK_N sets another number of series, only to test that the program runs.
Companion code of Zharnikov (2026br); MIT licence.

Where the declaration left a choice
-----------------------------------
Series
 1. Each case (row, correlation, weeks) has its own fresh series; the step of 1.5 is added to the
    same series that are read with nothing changed. The first week is drawn from the stationary
    distribution, as in check.py. The step is 1.5 in units of the series' own standard deviation,
    which is 1 by construction, and not of any estimate from the window.
 2. "The windows the rule reads" is decided by the screen alone (lag-1 correlation of the weeks
    before about their trend line, refused if above .3): every length here meets the minimum
    lengths, and the volume step does not apply to simulated series. The start is not taken to
    follow a bad spell, so no week is left out of the lines. The step cannot change the screen.
 3. The declaration asks for Wilson intervals. The file has no column for them; it gives the
    number of series, from which they follow.
Row B2
 4. The repeated reading redoes the count and the count needed for the first 8, 9, ... 26 weeks
    after. The weeks before, the lines, the margin and the screen never change, so a series is
    read at every week or at none.
 5. "Better" for the repeated reading is the direction of the first claim; a later claim the other
    way is not looked at. One reading cannot be both, as the count needed is over half the weeks.
 6. "Better" for the charts in row B2 is any signal on the better side by that week, also when a
    signal on the worse side came earlier: only the two-line rule is said to stop at a claim.
Charts of row B4
 7. The note's two chart readings use its own constant, 2.66 times the mean moving range. The new
    charts use sigma = mean moving range / 1.128. The two differ in the fourth figure. The moving
    range is that of the weeks before only; the step from the last week before to the first week
    after is not in it.
 8. "Beyond" and "exceeds" are strict for every limit.
 9. The run of eight is counted within the weeks after alone: it cannot begin in the weeks before.
    A week exactly on the centre is on neither side and ends the run.
10. Where a window has signals on both sides it counts as "better" and as "worse", and once in
    "either". This is applied to the run alone, the cumulative sum and the weighted average too.
11. Cumulative sum: a sum is not set back to zero after a signal, which does not matter as one
    signal is enough. No head start. k and h are multiples of the estimated sigma.
12. Weighted average: the limits are the constant ones as the declaration writes them, not the
    narrower ones for the first weeks. The first weighted value is lambda times the first week
    after plus (1 - lambda) times the centre.
Run-chart rules
13. The median of an even number of weeks is the midpoint of the two middle ones.
14. A week on the median is dropped: it neither ends a run nor makes a crossing, and the weeks on
    its two sides become neighbours. (With continuous values this has probability zero except by
    rounding.)
15. The lower 5th percentile of the binomial distribution is the smallest k with P(X <= k) >= .05,
    and "fewer" is strict. This gives 6 for 20 weeks and 8 for 24, as in the source.
16. log2(n) + 3 can never end in exactly one half for whole n, so the way halves are rounded does
    not matter. With no week off the median there is no signal.
17. A signal from runs or crossings within the weeks before alone counts, since the whole window is
    used; its direction comes from the weeks after, as the declaration says. "Better" and "worse"
    cannot both occur here.
Segmented regression
18. The change of slope is written as in equation 1 of Turner et al.: (t - T) D, with T the first
    week after. The change of level is therefore the gap between the two lines at the first week
    after, not at the last week before or half way. The first slope is also counted from T, which
    alters the intercept only.
19. Ordinary least squares has a closed form and is never "not converged".
20. All tests use the residual variance on n - 4 degrees of freedom: for the two other estimations
    it is the residual sum of squares of the transformed data (the generalised least squares
    quadratic form) over n - 4, with the estimated correlation treated as known. A claim is
    |t| above the .975 point of the t distribution.
21. Prais-Winsten, the correlation: the products of neighbouring residuals over the sum of ALL
    squared residuals, the estimate the two-line rule's screen uses, always inside (-1, 1). Other
    software divides by the sum without the last (or the first) residual, or uses the
    Durbin-Watson statistic. The residuals are those of the untransformed data about the current
    line. No correction for small samples.
22. Prais-Winsten, the first week is kept, multiplied by the square root of 1 - r squared.
23. Prais-Winsten, the stopping rule: fit by least squares, estimate r; then fit with r, estimate
    again, and stop when the new estimate is less than .001 from the r just used. The test is
    that of the last fit made, the one with the r just used; there is no further fit. The first
    estimate is not compared with zero. At most 100 fits after the least-squares one; a series
    still moving then is "not converged".
24. Restricted likelihood: the variance and the coefficients are profiled out, and the restricted
    log-likelihood is a function of the correlation r alone:
    -((n - 4) log S(r) - log(1 - r^2) + log det X'P(r)X) / 2, where P(r) is the inverse of the
    autoregressive correlation matrix times (1 - r^2) and S(r) the residual quadratic form. The
    errors are stationary from the first week.
25. Its maximum is sought on a grid of .01 from -.99 to .99 and then by golden-section search
    between the two neighbours of the best grid point, to a width below .000001. The highest of
    several local maxima is taken, which a search from one starting value might not find.
26. Restricted likelihood, "not converged": the likelihood is highest at an end of the interval
    (within .00001 of -.99 or .99), so there is no maximum inside it. The declaration does not
    say this; the other reading would accept the end value as the estimate. It would test the
    change of level with r = .99.
27. The share not converged is over the same series as the rates of its line: all, or those read.
"""

import csv
import os
import sys
from math import comb, log2, sqrt
from pathlib import Path

import numpy as np
from scipy import stats

SEED = 20261231
N = int(os.environ.get("CHECK_N", 40000))
CORRELATIONS = (0, 0.2, 0.5, 0.8)
HORIZONS = (8, 12, 18, 26)
HEADER = [
    "row",
    "case",
    "weeks",
    "reading",
    "windows",
    "change",
    "week",
    "series",
    "either",
    "better",
    "not_converged",
]


def ar1(rng, count, length, rho):
    """`count` stationary first-order autoregressive normal series with unit variance."""
    y = rng.standard_normal((count, length))
    for t in range(1, length):
        y[:, t] = rho * y[:, t - 1] + sqrt(1 - rho * rho) * y[:, t]
    return y


def seen(flags):
    """Whether a flag has been raised by each week (series x weeks)."""
    return np.logical_or.accumulate(flags, axis=1)


# The two-line rule


def need(m):
    """The smallest count of m weeks that fair coins reach with a probability of at most .05."""
    tail, k = 0, m + 1
    while k > 0 and 20 * (tail + comb(m, k - 1)) <= 2**m:
        tail += comb(m, k - 1)
        k -= 1
    return k


def two_line(before, after):
    """(below both lines, above both lines, readable): the first two are series x weeks after."""
    n, m = before.shape[1], after.shape[1]
    x = np.arange(n) - (n - 1) / 2
    centre = before.mean(1, keepdims=True)
    slope = (before @ x / (x @ x))[:, None]
    rest = before - centre - slope * x
    lagged = (rest[:, 1:] * rest[:, :-1]).sum(1)
    readable = lagged <= 0.3 * (rest**2).sum(1)
    margin = 0.25 * before.std(1, ddof=1, keepdims=True)
    line = centre + slope * (np.arange(n, n + m) - (n - 1) / 2)
    below = after < np.minimum(centre, line) - margin
    above = after > np.maximum(centre, line) + margin
    return below, above, readable


def two_line_claims(below, above, readable, m):
    """(better, worse) for one reading made on the first m weeks after."""
    k = need(m)
    better = (below[:, :m].sum(1) >= k) & readable
    worse = (above[:, :m].sum(1) >= k) & readable
    return better, worse


def repeated(below, above, readable, first=8):
    """The first claim of a reading made after each week from `first` on, by week after.

    (better, worse), each series x weeks after: whether the series has stopped by that week with
    that claim. The weeks before `first` are False."""
    count, weeks = below.shape
    better = np.zeros((count, weeks), dtype=bool)
    worse = np.zeros((count, weeks), dtype=bool)
    stopped = np.zeros(count, dtype=np.int8)  # 0 running, -1 better, 1 worse
    for m in range(first, weeks + 1):
        good, bad = two_line_claims(below, above, readable, m)
        stopped = np.where((stopped == 0) & good, -1, stopped)
        stopped = np.where((stopped == 0) & bad, 1, stopped)
        better[:, m - 1] = stopped == -1
        worse[:, m - 1] = stopped == 1
    return better, worse


# Charts. Each returns (better, worse) by week after: whether there was a signal by then.


def centre_and_range(before):
    """The average of the weeks before and their mean moving range, as columns."""
    moving = np.abs(np.diff(before, axis=1)).mean(1, keepdims=True)
    return before.mean(1, keepdims=True), moving


def limits(after, centre, distance):
    return seen(after < centre - distance), seen(after > centre + distance)


def run_of(flags, length=8):
    """Whether `length` flags in a row have been completed by each week."""
    run = np.zeros(flags.shape[0], dtype=int)
    out = np.zeros(flags.shape, dtype=bool)
    for t in range(flags.shape[1]):
        run = np.where(flags[:, t], run + 1, 0)
        out[:, t] = run >= length
    return seen(out)


def run_alone(after, centre):
    return run_of(after < centre), run_of(after > centre)


def cusum(after, centre, sigma, h, k=0.5):
    z = (after - centre) / sigma
    low = high = np.zeros(len(z))
    better, worse = np.zeros(z.shape, dtype=bool), np.zeros(z.shape, dtype=bool)
    for t in range(z.shape[1]):
        low = np.maximum(0, low - z[:, t] - k)
        high = np.maximum(0, high + z[:, t] - k)
        better[:, t], worse[:, t] = low > h, high > h
    return seen(better), seen(worse)


def ewma(after, centre, sigma, lam, wide=3.0):
    z = (after - centre) / sigma
    limit = wide * sqrt(lam / (2 - lam))
    average = np.zeros(len(z))
    path = np.empty(z.shape)
    for t in range(z.shape[1]):
        average = lam * z[:, t] + (1 - lam) * average
        path[:, t] = average
    return seen(path < -limit), seen(path > limit)


# The run-chart rules


def longest_allowed(n):
    """A longer run than this is a signal, with n weeks off the median."""
    return round(log2(n) + 3)


def fewest_crossings(n):
    """Fewer crossings than this is a signal, with n weeks off the median."""
    total, k = 1, 0
    while 20 * total < 2 ** (n - 1):
        k += 1
        total += comb(n - 1, k)
    return k


def runs_and_crossings(side):
    """(weeks off the median, longest run, crossings) from signs, series x weeks; 0 is dropped."""
    count = side.shape[0]
    last = np.zeros(count, dtype=int)
    run, longest, crossings, useful = (np.zeros(count, dtype=int) for _ in range(4))
    for t in range(side.shape[1]):
        s = side[:, t].astype(int)
        off = s != 0
        same = s == last
        crossings += off & (last != 0) & ~same
        run = np.where(off, np.where(same, run + 1, 1), run)
        longest = np.maximum(longest, run)
        useful += off
        last = np.where(off, s, last)
    return useful, longest, crossings


def run_chart(before, after):
    """(better, worse) for the whole window, one value a series."""
    middle = np.median(before, axis=1, keepdims=True)
    side = np.sign(np.concatenate([before, after], axis=1) - middle)
    useful, longest, crossings = runs_and_crossings(side)
    sizes = range(1, side.shape[1] + 1)
    longest_table = np.array([0] + [longest_allowed(n) for n in sizes])
    crossing_table = np.array([0] + [fewest_crossings(n) for n in sizes])
    signal = longest > longest_table[useful]
    signal |= crossings < crossing_table[useful]
    balance = side[:, before.shape[1] :].sum(1)
    return signal & (balance < 0), signal & (balance > 0)


# Segmented regression


def design(n, m):
    """Intercept, slope, change of level, change of slope; time is 0 at the first week after."""
    t = np.arange(-n, m, dtype=float)
    d = (t >= 0).astype(float)
    return np.column_stack([np.ones(n + m), t, d, t * d])


class Segmented:
    """Generalised least squares for many series and one design, at any correlation r.

    With the Prais-Winsten transformation the inner product of two series u and v is
    sum(u v) - r sum(u_t v_(t-1) + u_(t-1) v_t) + r^2 sum(u v without the first and last week),
    so three sums per pair of columns are enough for every r."""

    def __init__(self, y, n):
        self.y, self.x = y, design(n, y.shape[1] - n)
        x = self.x
        self.free = x.shape[0] - x.shape[1]
        cross = x[1:].T @ x[:-1]
        self.xx = (x.T @ x, cross + cross.T, x[1:-1].T @ x[1:-1])
        self.xy = (
            y @ x,
            y[:, 1:] @ x[:-1] + y[:, :-1] @ x[1:],
            y[:, 1:-1] @ x[1:-1],
        )
        self.yy = (
            (y * y).sum(1),
            2 * (y[:, 1:] * y[:, :-1]).sum(1),
            (y[:, 1:-1] ** 2).sum(1),
        )

    def solve(self, r, which=slice(None)):
        """(coefficients, residual quadratic form, X'PX, its inverse).

        r is an array with one value a series, or one value for all."""
        r = np.atleast_1d(np.asarray(r, dtype=float))
        a, b, c = self.xx
        xx = a - r[:, None, None] * b + r[:, None, None] ** 2 * c
        a, b, c = (part[which] for part in self.xy)
        xy = a - r[:, None] * b + r[:, None] ** 2 * c
        a, b, c = (part[which] for part in self.yy)
        yy = a - r * b + r**2 * c
        inverse = np.linalg.inv(xx)
        beta = np.einsum("...ij,...j->...i", inverse, xy)
        return beta, yy - (beta * xy).sum(1), xx, inverse

    def level(self, r):
        """(change of level, its t value) at the correlations r."""
        beta, square, _, inverse = self.solve(r)
        error = np.sqrt(square / self.free * inverse[:, 2, 2])
        return beta[:, 2], beta[:, 2] / error

    def lag(self, beta, which=slice(None)):
        """The lag-1 correlation of the residuals about the lines `beta`."""
        e = self.y[which] - beta @ self.x.T
        return (e[:, 1:] * e[:, :-1]).sum(1) / (e * e).sum(1)

    def prais_winsten(self, tolerance=0.001, most=100):
        """(the correlation used by the last fit, converged)."""
        r = self.lag(self.solve(0.0)[0])
        converged = np.zeros(len(r), dtype=bool)
        for _ in range(most):
            moving = np.flatnonzero(~converged)
            if not len(moving):
                break
            new = self.lag(self.solve(r[moving], moving)[0], moving)
            done = np.abs(new - r[moving]) < tolerance
            converged[moving[done]] = True
            r[moving[~done]] = new[~done]
        return r, converged

    def restricted(self, r):
        """The restricted log-likelihood at r, up to a constant."""
        _, square, xx, _ = self.solve(r)
        r = np.atleast_1d(np.asarray(r, dtype=float))
        determinant = np.linalg.slogdet(xx)[1]
        return -0.5 * (self.free * np.log(square) - np.log(1 - r**2) + determinant)

    def reml(self, end=0.99, step=0.01, width=1e-6):
        """(the correlation of highest restricted likelihood, whether it is inside the interval)."""
        grid = np.linspace(-end, end, round(2 * end / step) + 1)
        best = np.argmax(np.stack([self.restricted(g) for g in grid]), axis=0)
        low = grid[np.maximum(best - 1, 0)]
        high = grid[np.minimum(best + 1, len(grid) - 1)]
        golden = (sqrt(5) - 1) / 2
        left, right = high - golden * (high - low), low + golden * (high - low)
        f_left, f_right = self.restricted(left), self.restricted(right)
        while (high - low).max() > width:
            up = f_left < f_right  # the maximum is in [left, high]
            low, high = np.where(up, left, low), np.where(up, high, right)
            probe = np.where(
                up, low + golden * (high - low), high - golden * (high - low)
            )
            f_probe = self.restricted(probe)
            left, right = np.where(up, right, probe), np.where(up, probe, left)
            f_left, f_right = (
                np.where(up, f_right, f_probe),
                np.where(up, f_probe, f_left),
            )
        r = (low + high) / 2
        return r, np.abs(r) < end - 1e-5


def regressions(before, after):
    """{reading: (better, worse, not converged)}."""
    model = Segmented(np.concatenate([before, after], axis=1), before.shape[1])
    count = len(before)
    critical = stats.t.ppf(0.975, model.free)
    estimates = {
        "regression, ols": (np.zeros(count), np.ones(count, dtype=bool)),
        "regression, prais-winsten": model.prais_winsten(),
        "regression, reml": model.reml(),
    }
    out = {}
    for name, (r, converged) in estimates.items():
        change, t = model.level(r)
        claim = converged & (np.abs(t) > critical)
        out[name] = (claim & (change < 0), claim & (change > 0), ~converged)
    return out


# The rows


def b4_readings(before, after):
    """({reading: (better, worse, not converged or None)}, readable)."""
    below, above, readable = two_line(before, after)
    centre, moving = centre_and_range(before)
    sigma = moving / 1.128
    beyond, run = limits(after, centre, 2.66 * moving), run_alone(after, centre)
    by_week = {
        "chart, limits": beyond,
        "chart, limits and run": (beyond[0] | run[0], beyond[1] | run[1]),
        "run alone": run,
        "cusum, h 4": cusum(after, centre, sigma, 4),
        "cusum, h 5": cusum(after, centre, sigma, 5),
        "ewma, lambda 0.2": ewma(after, centre, sigma, 0.2),
        "ewma, lambda 0.3": ewma(after, centre, sigma, 0.3),
    }
    out = {k: (b[:, -1], w[:, -1], None) for k, (b, w) in by_week.items()}
    out["two-line rule"] = (
        *two_line_claims(below, above, readable, after.shape[1]),
        None,
    )
    out["run-chart rules"] = (*run_chart(before, after), None)
    out |= regressions(before, after)
    order = (
        "two-line rule",
        "chart, limits",
        "chart, limits and run",
        "run alone",
        "run-chart rules",
        "cusum, h 4",
        "cusum, h 5",
        "ewma, lambda 0.2",
        "ewma, lambda 0.3",
        "regression, ols",
        "regression, prais-winsten",
        "regression, reml",
    )
    return {name: out[name] for name in order}, readable


def b2_readings(before, after):
    """({reading: week -> (better, worse)}, readable)."""
    below, above, readable = two_line(before, after)
    centre, moving = centre_and_range(before)
    beyond, run = limits(after, centre, 2.66 * moving), run_alone(after, centre)
    again = repeated(below, above, readable)
    with_run = (beyond[0] | run[0], beyond[1] | run[1])

    def at(pair):
        return {w: (pair[0][:, w - 1], pair[1][:, w - 1]) for w in HORIZONS}

    single = {w: two_line_claims(below, above, readable, w) for w in HORIZONS}
    return {
        "two-line rule, repeated": at(again),
        "two-line rule, single": single,
        "chart, limits": at(beyond),
        "chart, limits and run": at(with_run),
    }, readable


def percent(flags, among):
    """The percentage of the series `among` with the flag, two decimals; empty if there are none."""
    return f"{100 * flags[among].mean():.2f}" if among.any() else ""


def lines_b4(rng):
    for rho in CORRELATIONS:
        for n, m in ((26, 12), (12, 8)):
            y = ar1(rng, N, n + m, rho)
            for change in (0, 1.5) if rho in (0, 0.2) else (0,):
                readings, readable = b4_readings(y[:, :n], y[:, n:] - change)
                windows = {"all": np.ones(N, dtype=bool), "read": readable}
                for name, (better, worse, failed) in readings.items():
                    for label, among in windows.items():
                        yield [
                            "B4",
                            f"correlation {rho}",
                            f"{n}+{m}",
                            name,
                            label,
                            change,
                            "",
                            int(among.sum()),
                            "" if change else percent(better | worse, among),
                            percent(better, among),
                            "" if failed is None else percent(failed, among),
                        ]


def lines_b2(rng):
    for rho in CORRELATIONS:
        for n in (26, 12):
            m = max(HORIZONS)
            y = ar1(rng, N, n + m, rho)
            readings, readable = b2_readings(y[:, :n], y[:, n:])
            windows = {"all": np.ones(N, dtype=bool), "read": readable}
            for name, by_week in readings.items():
                for label, among in windows.items():
                    if label == "read" and not name.startswith("two-line"):
                        continue
                    for week, (better, worse) in by_week.items():
                        yield [
                            "B2",
                            f"correlation {rho}",
                            f"{n}+{m}",
                            name,
                            label,
                            0,
                            week,
                            int(among.sum()),
                            percent(better | worse, among),
                            percent(better, among),
                            "",
                        ]


def show(line):
    row, case, weeks, name, windows, change, week, series, either, better, failed = line
    text = f"{row} {case}, {weeks}, change {change}, {name}, {windows} ({series})"
    text += f", week {week}" if week else ""
    text += f": either {either}" if either else ":"
    text += f" better {better}"
    print(text + (f" not converged {failed}" if failed else ""))


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: check_declared.py OUT_DIR")
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    with open(folder / "check_declared.csv", "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(HEADER)
        for lines in (lines_b2(rng), lines_b4(rng)):
            for line in lines:
                out.writerow(line)
                show(line)


if __name__ == "__main__":
    main()
