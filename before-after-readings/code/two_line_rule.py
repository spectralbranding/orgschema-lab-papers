"""The two-line rule: reading a weekly series before and after a change.

Whether the weeks after can be told apart from the ordinary variation of the weeks before; and, before
a change starts, how large a change that reading would find.

The core is the conservative dual-criteria method of Fisher, Kelley and Lomas (2003,
doi:10.1901/jaba.2003.36-387): the average line and the least-squares trend line of the weeks before
are extended over the weeks after; a week after counts when it lies beyond both lines by a margin, a
share of the ordinary spread (standard deviation) of the weeks before; the count needed is the
smallest one that tosses of a fair coin reach in at most `chance_at_most` of cases. Three additions:
no reading when neighbouring weeks before are correlated above `carry_over_at_most`; minimum numbers
of weeks; and, where the change was started after a bad spell, the last `bad_spell_weeks` before it
are left out of the lines. The parameters are in parameters.json. Standard library only: a person can
redo the reading on the chart.

`plan` answers before the start. It draws simulated series around a steady level, asks of each what
change its weeks after would have needed to be read as better, and takes the size that is enough in
`found_share` of them. A change to the worse needs the same size.

MIT licence. Companion code of Zharnikov (2026br)."""

from __future__ import annotations

from functools import lru_cache
from math import ceil, comb
from random import Random
from statistics import mean, stdev

NOT_APART = "not_told_apart"


def needed(weeks: int, chance: float) -> int:
    """The smallest count of `weeks` that coin tosses reach with a probability of at most `chance`; weeks + 1 if none."""
    for k in range(weeks + 1):
        if sum(comb(weeks, i) for i in range(k, weeks + 1)) / 2**weeks <= chance:
            return k
    return weeks + 1


def trend(y: list[float]) -> float:
    """The least-squares slope per week."""
    c = (len(y) - 1) / 2
    return sum((i - c) * v for i, v in enumerate(y)) / sum(
        (i - c) ** 2 for i in range(len(y))
    )


def carry_over(y: list[float]) -> float:
    """The correlation of neighbouring weeks once the straight trend is removed; 0 for a series on its own line."""
    m, b, c = mean(y), trend(y), (len(y) - 1) / 2
    r = [v - m - b * (i - c) for i, v in enumerate(y)]
    total = sum(x * x for x in r)
    return (
        sum(p * q for p, q in zip(r, r[1:])) / total
        if total > 1e-12 * max(1.0, m * m)
        else 0.0
    )


def base_weeks(before: list[float], bad_spell: bool, par: dict) -> list[float]:
    """The weeks before that the lines are drawn from."""
    return before[: -par["bad_spell_weeks"]] if bad_spell else before


def refusal(before: list[float], bad_spell: bool, items: int, par: dict) -> str | None:
    """Why the weeks before cannot carry a reading, or None."""
    base = base_weeks(before, bad_spell, par)
    if len(base) < par["weeks_before"]:
        return "too_few_weeks"
    if items / len(before) < par["items_per_week"]:
        return "too_few_items"
    return "weeks_carry_over" if carry_over(base) > par["carry_over_at_most"] else None


def read(
    before: list[float],
    after: list[float],
    higher_better: bool,
    bad_spell: bool,
    items: int,
    par: dict,
) -> dict:
    """{reading, better, worse, needed, weeks, why}: better, worse or not_told_apart, the weeks counted on each side of
    both lines, and, where the series cannot carry a reading, why. `items` is the number of items the weeks before
    count."""
    base = base_weeks(before, bad_spell, par)
    out = {
        "reading": NOT_APART,
        "weeks": len(after),
        "needed": needed(len(after), par["chance_at_most"]),
    }
    why = (
        "too_few_weeks"
        if len(after) < par["weeks_after"]
        else refusal(before, bad_spell, items, par)
    )
    if why:
        return {**out, "why": why}
    m, b, c, margin = (
        mean(base),
        trend(base),
        (len(base) - 1) / 2,
        par["margin"] * stdev(base),
    )
    pairs = [(v, m + b * (len(before) + i - c)) for i, v in enumerate(after)]
    above = sum(v > max(m, t) + margin for v, t in pairs)
    below = sum(v < min(m, t) - margin for v, t in pairs)
    better, worse = (above, below) if higher_better else (below, above)
    out |= {"better": better, "worse": worse}
    if better >= out["needed"]:
        return {**out, "reading": "better"}
    if worse >= out["needed"]:
        return {**out, "reading": "worse"}
    return out


@lru_cache(maxsize=None)
def sizes(
    weeks: int,
    left_out: int,
    first: int,
    last: int,
    margin: float,
    chance: float,
    carried: float,
    most: float,
    share: float,
) -> dict[int, float]:
    """For each number of weeks after from `first` to `last`, the change, in ordinary spreads of the `weeks` before, that
    is read in `share` of 2,000 invented series. The seed is fixed, so the same question gets the same answer.
    """
    rng, need, found = (
        Random(0),
        {n: needed(n, chance) for n in range(first, last + 1)},
        [],
    )
    fresh, c = (1 - carried**2) ** 0.5, (weeks - 1) / 2
    while len(found) < 2000:
        y = [rng.gauss(0, 1)]
        while len(y) < weeks + left_out + last:
            y.append(carried * y[-1] + fresh * rng.gauss(0, 1))
        base = y[:weeks]
        if carry_over(base) > most:  # would not be read
            continue
        m, b, spread = mean(base), trend(base), stdev(base)
        short = [
            max(m, m + b * (i - c)) + margin * spread - y[i]
            for i in range(weeks + left_out, len(y))
        ]
        found.append([sorted(short[:n])[need[n] - 1] / spread for n in need])
    return {
        n: sorted(x[k] for x in found)[ceil(share * len(found)) - 1]
        for k, n in enumerate(need)
    }


def plan(
    before: list[float], bad_spell: bool, items: int, worth: float | None, par: dict
) -> dict:
    """What the measure could show, before the change starts: {why} where it could carry no reading; otherwise {smallest},
    the smallest change found in `found_share` of cases, in the measure's own unit, by weeks waited, {least, least_weeks},
    the smallest of them and its wait, and, with a change `worth` having, {wait}: the fewest weeks that find it, or None
    if no wait up to `wait_at_most` does."""
    if why := refusal(before, bad_spell, items, par):
        return {"why": why}
    base = base_weeks(before, bad_spell, par)
    unit = sizes(
        len(base), len(before) - len(base), par["weeks_after"], par["wait_at_most"], par["margin"], par["chance_at_most"],
        par["carry_over_assumed"], par["carry_over_at_most"], par["found_share"],
    )  # fmt: skip
    smallest = {n: float(f"{x * stdev(base):.2g}") for n, x in unit.items()}
    least = min(smallest.values())
    out = {
        "smallest": smallest,
        "least": least,
        "least_weeks": min(n for n, x in smallest.items() if x == least),
    }
    if worth is not None:
        out["wait"] = next((n for n, x in smallest.items() if x <= worth), None)
    return out
