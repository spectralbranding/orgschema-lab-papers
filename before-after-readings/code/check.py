"""A second program for the main simulated figures of study.py and for the sizes of planning.py.

    uv run --no-project --with numpy python check.py          (under a minute; no data needed)

Written apart from both, with other code (numpy, vectorised) and another seed, so that an error in
the first program's reading of the rule would show as a disagreement. 40,000 series per case.
Companion code of Zharnikov (2026br); MIT licence. The comparison with widened chart limits that
the first version of this program printed is removed: the paper does not use it."""

from math import comb

import numpy as np

rng = np.random.default_rng(20261228)
N = 40000


def ar1(length, rho):
    y = np.empty((N, length))
    y[:, 0] = rng.standard_normal(N)
    for t in range(1, length):
        y[:, t] = rho * y[:, t - 1] + np.sqrt(1 - rho * rho) * rng.standard_normal(N)
    return y


def need(m):
    return next(
        k
        for k in range(m + 2)
        if sum(comb(m, i) for i in range(k, m + 1)) <= 0.05 * 2**m
    )


for rho in (0, 0.2):
    for n, m in ((26, 12), (12, 8), (26, 18)):
        y = ar1(n + m, rho)
        x = np.arange(n + m)
        slope, level = np.polyfit(x[:n], y[:, :n].T, 1)
        base, after = y[:, :n], y[:, n:]
        rest = base - level[:, None] - slope[:, None] * x[:n]
        readable = (rest[:, 1:] * rest[:, :-1]).sum(1) <= 0.3 * (rest**2).sum(1)
        centre, sd = base.mean(1, keepdims=True), base.std(1, ddof=1, keepdims=True)
        line = level[:, None] + slope[:, None] * x[n:]
        low, high = np.minimum(centre, line) - sd / 4, np.maximum(centre, line) + sd / 4
        k = need(m)

        def two_line(z):
            return ((z < low).sum(1) >= k) & readable, (
                (z > high).sum(1) >= k
            ) & readable

        third = np.abs(np.diff(base, axis=1)).mean(1, keepdims=True) * 2.66 / 3

        def chart(z, wide=3.0):
            return (z < centre - wide * third).any(1), (z > centre + wide * third).any(
                1
            )

        either = lambda r: 100 * (r[0] | r[1]).mean()  # noqa: E731
        k_false = either(two_line(after))
        gap = np.sort((after - low) / sd, axis=1)[
            readable
        ]  # a fall of this size puts the week below the lower line
        print(
            f"correlation {rho}, {n}+{m}: claims with nothing changed two-line rule {k_false:.1f}, chart limits {either(chart(after)):.1f};"
            f" a fall of 1.5 found two-line rule {100 * two_line(after - 1.5)[0].mean():.0f}, chart limits {100 * chart(after - 1.5)[0].mean():.0f};"
            f" smallest change found in 80%: {np.quantile(gap[:, k - 1], 0.8):.2f} spreads"
        )

# Sizes of the planning function for three cases, in spreads, at a correlation of 0.2
for n, left_out, waits in (
    (12, 0, (8, 11, 13)),
    (26, 0, (8, 13, 23)),
    (22, 4, (8, 18)),
):
    y = ar1(n + left_out + max(waits), 0.2)
    x = np.arange(y.shape[1])
    slope, level = np.polyfit(x[:n], y[:, :n].T, 1)
    base = y[:, :n]
    rest = base - level[:, None] - slope[:, None] * x[:n]
    readable = (rest[:, 1:] * rest[:, :-1]).sum(1) <= 0.3 * (rest**2).sum(1)
    centre, sd = base.mean(1, keepdims=True), base.std(1, ddof=1, keepdims=True)
    line = level[:, None] + slope[:, None] * x[n + left_out :]
    gap = ((y[:, n + left_out :] - np.minimum(centre, line) + sd / 4) / sd)[readable]
    sizes = {
        m: round(
            float(np.quantile(np.sort(gap[:, :m], axis=1)[:, need(m) - 1], 0.8)), 2
        )
        for m in waits
    }
    print(f"{n} weeks before, {left_out} left out: {sizes}")
