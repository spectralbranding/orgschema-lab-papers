"""The readings of rows B3, B4, B5 and B7, on many series at once (numpy).

Imported by other_readings.py, past_start.py and run_lengths.py; it draws no series and computes no
rate. Every function takes arrays with one series a row and one week a column. Lower is better
throughout: a signal on the low side reads "better", on the high side "worse".

The readings of the note
- `two_line`: the two-line rule of two_line_rule.py (lines, margin, count, minimum lengths, screen,
  bad spell), reading for reading; test_readings.py compares it with `two_line_rule.read`.
- `chart`: the note's chart (study.py): centre at the average of the weeks before, limits at 2.66
  times their mean moving range; with `run`, eight weeks after in a row on one side of the centre.

The readings of row B4 (declaration of 30 December 2026), with the source of each setting
- `centre_sigma`: the average of the weeks before, and their mean moving range divided by 1.128.
- `run_of_eight`: eight weeks in a row on one side of the centre, with no limits.
- `run_chart`: the two rules of Anhoj and Olesen (2014, doi:10.1371/journal.pone.0113825) about the
  median of the weeks before, counted over the whole window as in Anhoj (2015,
  doi:10.1371/journal.pone.0121349).
- `cusum`: the tabular cumulative sum of the NIST/SEMATECH handbook, section 6.3.2.3.
- `ewma`: the exponentially weighted average of the handbook, section 6.3.2.4.
- `regression`: the segmented model of Turner et al. (2021, doi:10.1186/s12874-021-01364-0,
  equation 1), by ordinary least squares, Prais-Winsten and restricted maximum likelihood.

Where the declaration left a choice, and what is done here (fixed before the first run)
1. Run-chart rules. A week on the median is passed over: it neither ends a run nor counts as a
   crossing, and the weeks on either side of it are neighbours. With fewer than two weeks off the
   median there is no signal. The lower 5th percentile of the binomial is the smallest count c with
   P(X <= c) >= .05 (R's qbinom), which reproduces the source's examples (20 points: 7 and 6; 24
   points: 8 and 8).
2. Prais-Winsten. The lag-1 correlation of the residuals is the sum of products of neighbouring
   residuals over the sum of their squares, the estimate the two-line rule's screen uses; it cannot
   reach 1. The residuals are those of the untransformed model. The first fit is ordinary least
   squares, which is the fit with a correlation of zero, so an estimate within .001 of zero already
   stops the search. When an estimate moves by less than .001 the model is fitted once more with it
   and that fit is read. A series still moving after 100 estimates has not converged.
3. Restricted maximum likelihood. The errors are a stationary first-order autoregression. The
   restricted likelihood is profiled over the correlation: evaluated at -.99, -.98, ..., .99, then
   the best of these is refined by a golden-section search between its two neighbours. The
   declaration does not say what "does not converge" means for a search between two ends. Read
   here: the estimation has not converged when the likelihood is highest at an end (within .00001
   of -.99 or .99), since no maximum was then found between them; such a window is no claim. The
   other reading, which takes the end value as the estimate, is reported beside it under the name
   "regression, reml, end value kept".
4. Standard errors of the generalised fits use the residual variance on n - 4 degrees of freedom,
   and the t distribution on n - 4 degrees of freedom gives the test, as the declaration says.
5. Exponentially weighted chart. The limits are the fixed ones the declaration names (L sigma times
   the square root of lambda / (2 - lambda)), not the narrower limits of the first weeks.
6. "Exceeds" and "beyond" are strict inequalities everywhere.
7. A window the segmented model fits exactly (its least-squares residual sum of squares is at most
   1e-12 times the larger of 1 and its sum of squares, the test two_line_rule.py uses for a series on
   its own line) has no residual variance and so no t value. It is counted as not converged under
   every estimation, least squares included, and claims nothing. Such windows occur only in the
   public sets (a product that sold nothing, a request type at 100%).

Companion code of Zharnikov (2026br); MIT licence.
"""

import math

import numpy as np

from two_line_rule import needed

GOLDEN = (5**0.5 - 1) / 2


# The readings of the note
def two_line(before, after, par, bad_spell=False, margin=None):
    """{read, better, worse, gap_better, gap_worse}. `read`: the rule makes a reading. `gap_better` is, for each
    series, the largest margin (in standard deviations of the weeks before) at which it would still be read as
    better: the reading is "better" exactly when the rule reads the series and gap_better exceeds the margin.
    """
    margin = par["margin"] if margin is None else margin
    base = before[:, : -par["bad_spell_weeks"]] if bad_spell else before
    n_before, n_base, n_after = before.shape[1], base.shape[1], after.shape[1]
    count = needed(n_after, par["chance_at_most"])
    c = (n_base - 1) / 2
    x = np.arange(n_base) - c
    m = base.mean(axis=1)
    b = (base * x).sum(axis=1) / (x * x).sum()
    rest = base - m[:, None] - b[:, None] * x
    total = (rest * rest).sum(axis=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        carried = np.where(
            total > 1e-12 * np.maximum(1.0, m * m),
            (rest[:, 1:] * rest[:, :-1]).sum(axis=1) / total,
            0.0,
        )
    long_enough = n_base >= par["weeks_before"] and n_after >= par["weeks_after"]
    read = (carried <= par["carry_over_at_most"]) & long_enough
    s = base.std(axis=1, ddof=1)
    line = m[:, None] + b[:, None] * (np.arange(n_before, n_before + n_after) - c)
    upper, lower = np.maximum(m[:, None], line), np.minimum(m[:, None], line)
    above = (after > upper + margin * s[:, None]).sum(axis=1)
    below = (after < lower - margin * s[:, None]).sum(axis=1)
    better = read & (below >= count)
    worse = read & ~better & (above >= count)
    with np.errstate(divide="ignore", invalid="ignore"):
        gap_better = np.sort((lower - after) / s[:, None], axis=1)[:, n_after - count]
        gap_worse = np.sort((after - upper) / s[:, None], axis=1)[:, n_after - count]
    return {
        "read": read,
        "better": better,
        "worse": worse,
        "gap_better": gap_better,
        "gap_worse": gap_worse,
    }


def rolling_count(flags, width):
    """For each week, how many of the last `width` weeks (fewer at the start) are flagged."""
    c = np.cumsum(flags, axis=1, dtype=np.int32)
    out = c.copy()
    out[:, width:] -= c[:, :-width]
    return out


def signals(d, unit, run, zones, limit=3.0):
    """Weeks at which a chart gives a signal on the high side of d, a distance from the centre; `unit` is one sigma."""
    hit = d > limit * unit
    if run:
        hit |= rolling_count(d > 0, 8) == 8
    if zones:
        hit |= rolling_count(d > 2 * unit, 3) >= 2
        hit |= rolling_count(d > unit, 5) >= 4
    return hit


def shewhart(z, run=False, zones=False, limit=3.0):
    """(low, high): weeks at which a signal is given on each side, for values z in sigma units from the centre.
    A week beyond `limit`; with `run`, eight in a row on one side; with `zones`, also two of three beyond 2 and four
    of five beyond 1 (the four Western Electric rules)."""
    return signals(-z, 1.0, run, zones, limit), signals(z, 1.0, run, zones, limit)


def chart_distance(before, after, drop=0):
    """(distance of each week after above the centre, mean moving range): the note's chart, from the weeks before
    less the last `drop`."""
    base = before[:, :-drop] if drop else before
    return after - base.mean(axis=1, keepdims=True), np.abs(np.diff(base, axis=1)).mean(
        axis=1, keepdims=True
    )


def chart(before, after, run=False, zones=False, drop=0, multiple=2.66):
    """(better, worse): the note's chart read on the weeks after. Both can be true for one series."""
    d, moving = chart_distance(before, after, drop)
    unit = multiple / 3 * moving
    return signals(-d, unit, run, zones).any(axis=1), signals(d, unit, run, zones).any(
        axis=1
    )


# The readings of row B4
def centre_sigma(before):
    """(centre, sigma): the average of the weeks before, and their mean moving range divided by 1.128."""
    return before.mean(axis=1), np.abs(np.diff(before, axis=1)).mean(axis=1) / 1.128


def run_of_eight(z):
    """(low, high): weeks that complete eight in a row on one side of the centre."""
    return rolling_count(z < 0, 8) == 8, rolling_count(z > 0, 8) == 8


def run_chart_limits(n):
    """(a, b) for n weeks off the median: a signal when the longest run is longer than a, or when the line is
    crossed fewer than b times."""
    total, c = 0, 0
    while True:
        total += math.comb(n - 1, c)
        if total >= 0.05 * 2 ** (n - 1):
            return round(math.log2(n) + 3), c
        c += 1


def run_chart(before, after):
    """(better, worse): the two run-chart rules about the median of the weeks before, counted over the whole
    window. A signal reads better when more weeks after lie below the median than above it, worse in the opposite
    case, and is no claim when the two numbers are equal."""
    median = np.median(before, axis=1, keepdims=True)
    side = np.sign(np.concatenate((before, after), axis=1) - median).astype(np.int8)
    n = len(side)
    last, run = np.zeros(n, np.int8), np.zeros(n, np.int32)
    longest, crossings = np.zeros(n, np.int32), np.zeros(n, np.int32)
    for t in range(side.shape[1]):
        s = side[:, t]
        off = s != 0
        same = off & (s == last)
        turned = off & (s != last)
        crossings += turned & (last != 0)
        run = np.where(same, run + 1, np.where(turned, 1, run))
        longest = np.maximum(longest, run)
        last = np.where(off, s, last)
    useful = (side != 0).sum(axis=1)
    limits = np.array(
        [
            (10**6, -1) if k < 2 else run_chart_limits(k)
            for k in range(side.shape[1] + 1)
        ]
    )
    signal = (longest > limits[useful, 0]) | (crossings < limits[useful, 1])
    below, above = (after < median).sum(axis=1), (after > median).sum(axis=1)
    return signal & (below > above), signal & (above > below)


def cusum(z, k=0.5, start=None):
    """(low, high): the two tabular cumulative sums after each week, for values z in sigma units from the centre.
    Each starts at zero (or at `start`), adds the week's distance on its side less k, and is never below zero.
    """
    low, high = np.empty(z.shape), np.empty(z.shape)
    lo, hi = (np.zeros(len(z)), np.zeros(len(z))) if start is None else start
    for t in range(z.shape[1]):
        lo = np.maximum(0.0, lo - z[:, t] - k)
        hi = np.maximum(0.0, hi + z[:, t] - k)
        low[:, t], high[:, t] = lo, hi
    return low, high


def ewma(z, lam):
    """The exponentially weighted average after each week, starting at the centre (zero), newest week weighted lam."""
    out, e = np.empty(z.shape), np.zeros(len(z))
    for t in range(z.shape[1]):
        e = lam * z[:, t] + (1 - lam) * e
        out[:, t] = e
    return out


def ewma_unit(lam):
    """The square root of lambda / (2 - lambda): the spread of the weighted average in sigma units."""
    return (lam / (2 - lam)) ** 0.5


# Segmented regression
def design(n, n_before):
    """Columns: level, slope, change of level at the start, change of slope after it (Turner et al. 2021, eq. 1)."""
    t = np.arange(1.0, n + 1)
    after = (t > n_before).astype(float)
    return np.column_stack((np.ones(n), t, after, (t - n_before - 1) * after))


def products(a, b):
    """The three coefficients (p0, p1, p2) of a*'b* = p0 - rho p1 + rho^2 p2, where a* and b* are a and b after the
    Prais-Winsten transformation with correlation rho. a: (..., n, i), b: (..., n, j).
    """
    at, bt = np.swapaxes(a, -1, -2), b
    p0 = at @ bt
    p1 = at[..., 1:] @ bt[..., :-1, :] + at[..., :-1] @ bt[..., 1:, :]
    p2 = at[..., 1:-1] @ bt[..., 1:-1, :]
    return p0, p1, p2


class Segmented:
    """Generalised least squares of the segmented model for many series, at any correlation of the errors."""

    def __init__(self, y, n_before):
        self.y, self.n = y, y.shape[1]
        self.x = design(self.n, n_before)
        self.xx = products(self.x, self.x)  # three (4, 4)
        self.xy = tuple(
            p[..., 0] for p in products(self.x, y[:, :, None])
        )  # three (N, 4)
        self.yy = tuple(
            p[..., 0, 0] for p in products(y[:, :, None], y[:, :, None])
        )  # three (N,)

    def fit(self, rho):
        """(coefficients, residual sum of squares after transformation, G = X*'X*), for one rho a series."""
        r, r2 = rho[:, None], (rho * rho)[:, None]
        g = self.xx[0] - r[:, :, None] * self.xx[1] + r2[:, :, None] * self.xx[2]
        xy = self.xy[0] - r * self.xy[1] + r2 * self.xy[2]
        beta = np.linalg.solve(g, xy[:, :, None])[:, :, 0]
        rss = (
            self.yy[0]
            - rho * self.yy[1]
            + rho * rho * self.yy[2]
            - (xy * beta).sum(axis=1)
        )
        return beta, rss, g

    def read(self, rho):
        """(change of level, its standard error) at the given correlations."""
        beta, rss, g = self.fit(rho)
        with np.errstate(invalid="ignore"):
            se = np.sqrt(rss / (self.n - 4) * np.linalg.inv(g)[:, 2, 2])
        return beta[:, 2], se

    def restricted(self, rho):
        """Minus twice the restricted log-likelihood, up to a constant, at the given correlations."""
        _, rss, g = self.fit(rho)
        with np.errstate(invalid="ignore", divide="ignore"):
            return (
                (self.n - 4) * np.log(rss)
                + np.linalg.slogdet(g)[1]
                - np.log(1 - rho * rho)
            )

    def residual_correlation(self, rho):
        beta, _, _ = self.fit(rho)
        e = self.y - beta @ self.x.T
        with np.errstate(invalid="ignore", divide="ignore"):
            return (e[:, 1:] * e[:, :-1]).sum(axis=1) / (e * e).sum(axis=1)


def regression(y, n_before, method):
    """{level, se, rho, converged}: the estimated change of level at the start, its standard error, the correlation
    of the errors used, and whether the estimation converged. method: "ols", "prais-winsten" or "reml".
    """
    model, n = Segmented(y, n_before), len(y)
    rho, converged = np.zeros(n), np.ones(n, dtype=bool)
    if method == "prais-winsten":
        converged[:] = False
        for _ in range(100):
            new = model.residual_correlation(rho)
            settled = ~converged & (np.abs(new - rho) < 0.001)
            rho = np.where(converged, rho, new)
            converged |= settled
            if converged.all():
                break
    elif method == "reml":
        grid = np.round(np.arange(-0.99, 0.991, 0.01), 2)
        value = np.stack([model.restricted(np.full(n, r)) for r in grid])
        best = np.nanargmin(np.where(np.isfinite(value), value, np.inf), axis=0)
        lo, hi = (
            grid[np.maximum(best - 1, 0)],
            grid[np.minimum(best + 1, len(grid) - 1)],
        )
        for _ in range(40):
            p, q = hi - GOLDEN * (hi - lo), lo + GOLDEN * (hi - lo)
            left = model.restricted(p) < model.restricted(q)
            lo, hi = np.where(left, lo, p), np.where(left, q, hi)
        rho = (lo + hi) / 2
    elif method != "ols":
        raise ValueError(method)
    level, se = model.read(rho)
    flat = model.fit(np.zeros(n))[1] <= 1e-12 * np.maximum(1.0, model.yy[0])
    converged &= np.isfinite(level) & np.isfinite(se) & (se > 0) & ~flat
    at_end = (np.abs(rho) > 0.99 - 1e-5) & (method == "reml")
    return {
        "level": level,
        "se": se,
        "rho": rho,
        "converged": converged,
        "at_end": at_end,
    }


# The t distribution, so that numpy is the only dependency
def incomplete_beta(a, b, x):
    """The regularised incomplete beta function, by its continued fraction."""
    if x <= 0 or x >= 1:
        return float(x >= 1)
    if x > (a + 1) / (a + b + 2):
        return 1 - incomplete_beta(b, a, 1 - x)
    front = math.exp(
        math.lgamma(a + b)
        - math.lgamma(a)
        - math.lgamma(b)
        + a * math.log(x)
        + b * math.log(1 - x)
    )
    tiny, f, c, d = 1e-300, 1.0, 1.0, 0.0
    for i in range(400):
        m = i // 2
        if i == 0:
            num = 1.0
        elif i % 2 == 0:
            num = m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m))
        else:
            num = -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))
        d = 1 + num * d
        d = 1 / (d if abs(d) > tiny else tiny)
        c = 1 + num / (c if abs(c) > tiny else tiny)
        f *= c * d
        if abs(1 - c * d) < 1e-14:
            break
    return front * (f - 1) / a


def t_two_sided_p(t, df):
    """The two-sided p-value of each t on df degrees of freedom."""
    return np.array(
        [incomplete_beta(df / 2, 0.5, df / (df + v * v)) for v in np.abs(t)]
    )


def t_critical(df, level=0.05):
    """The value that |t| exceeds with probability `level` on df degrees of freedom."""
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if t_two_sided_p([mid], df)[0] > level else (lo, mid)
    return (lo + hi) / 2
