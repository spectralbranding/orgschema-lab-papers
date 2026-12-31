"""Tests of readings.py, written before it (the declaration of 30 December 2026, row B4, "Tests before the run").

    uv run --no-project --with numpy --with pytest pytest test_readings.py      (about two minutes)

The first group is the declared one: run lengths with the centre and sigma known, on independent
normal values, against the published figures (run_lengths.py holds the figures and the simulation).
The second group checks each vectorised reading against something that does not depend on it: the
note's own functions, a worked example, or the matrix formula. None of them draws a series of the
kind the declared rows use, and none computes a rate of claims.

Companion code of Zharnikov (2026br); MIT licence.
"""

import json
import math
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import readings as rd  # noqa: E402
import run_lengths  # noqa: E402
import study as st  # noqa: E402
import two_line_rule as ws  # noqa: E402

PAR = json.loads((HERE / "parameters.json").read_text())


# 1. The declared tests: published run lengths with nothing changed
@pytest.mark.parametrize("name", [p[0] for p in run_lengths.PUBLISHED])
def test_run_length_equals_the_published_figure(name):
    got, se, published, allowed, _, _ = run_lengths.estimate(name)
    assert abs(got - published) <= allowed, (name, got, se, published)


# 2. Each reading against something that does not depend on it
def arbitrary(n, length, seed):
    """Windows that are not the declared series: uniform noise on a wandering level with a slope."""
    rng = np.random.default_rng(seed)
    wander = np.cumsum(rng.uniform(-0.4, 0.4, (n, length)), axis=1)
    slope = rng.uniform(-0.05, 0.05, (n, 1)) * np.arange(length)
    return (
        rng.uniform(-1.5, 1.5, (n, length))
        + wander * rng.integers(0, 2, (n, 1))
        + slope
    )


@pytest.mark.parametrize(
    "before,after,spell",
    [(26, 12, False), (12, 8, False), (16, 8, True), (26, 26, False)],
)
def test_two_line_rule_equals_the_note_s_function(before, after, spell):
    y = arbitrary(1500, before + after, 1)
    y[:, before:] += np.linspace(-2, 2, len(y))[
        :, None
    ]  # so that all three readings occur
    got = rd.two_line(y[:, :before], y[:, before:], PAR, bad_spell=spell)
    seen = set()
    for i, row in enumerate(y):
        r = ws.read(list(row[:before]), list(row[before:]), False, spell, 10**6, PAR)
        assert got["read"][i] == ("why" not in r)
        assert got["better"][i] == (r["reading"] == "better")
        assert got["worse"][i] == (r["reading"] == "worse")
        seen.add(r.get("why", r["reading"]))
    assert {"better", "worse", ws.NOT_APART, "weeks_carry_over"} <= seen


def test_two_line_rule_with_another_margin_counts_the_same_weeks():
    y = arbitrary(400, 20, 2)
    wide = dict(PAR, margin=0.6)
    got = rd.two_line(y[:, :12], y[:, 12:], PAR, margin=0.6)
    for i, row in enumerate(y):
        r = ws.read(list(row[:12]), list(row[12:]), False, False, 10**6, wide)
        assert got["better"][i] == (r["reading"] == "better")
        assert got["worse"][i] == (r["reading"] == "worse")


@pytest.mark.parametrize(
    "run,zones,drop", [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 0, 4), (1, 0, 4)]
)
def test_chart_equals_the_note_s_function(run, zones, drop):
    y = arbitrary(1500, 38, 3)
    y[:, 26:] += np.linspace(-1.5, 1.5, len(y))[:, None]
    better, worse = rd.chart(
        y[:, :26], y[:, 26:], run=bool(run), zones=bool(zones), drop=drop
    )
    rule = st.chart(bool(run), bool(zones), bool(drop))
    want = [rule(list(r[:26]), list(r[26:]), False) for r in y]
    assert list(better) == [w[0] for w in want]
    assert list(worse) == [w[1] for w in want]
    assert 0 < better.sum() < len(y) and 0 < worse.sum() < len(y)


def test_centre_and_sigma_are_the_average_and_the_mean_moving_range_over_1_128():
    centre, sigma = rd.centre_sigma(np.array([[1.0, 3.0, 2.0, 6.0]]))
    assert centre[0] == pytest.approx(3.0)
    assert sigma[0] == pytest.approx((2 + 1 + 4) / 3 / 1.128)


def test_run_of_eight_needs_eight_in_a_row_on_one_side():
    z = np.array(
        [
            [-1.0] * 8 + [1.0] * 4,
            [-1.0] * 7 + [1.0] * 5,
            [1.0, -1.0] + [1.0] * 8 + [-1.0] * 2,
            [-1.0, -1.0, -1.0, 0.0, -1.0, -1.0, -1.0, -1.0, -1.0, 1.0, 1.0, 1.0],
        ]
    )
    low, high = rd.run_of_eight(z)
    assert low.any(axis=1).tolist() == [True, False, False, False]
    assert high.any(axis=1).tolist() == [False, False, True, False]
    assert low[0].argmax() == 7 and high[2].argmax() == 9


def test_run_chart_limits_are_those_of_the_source_s_examples():
    # Anhoj and Olesen (2014): 20 useful points give 7 and 6, 24 give 8 and 8.
    assert rd.run_chart_limits(20) == (7, 6)
    assert rd.run_chart_limits(24) == (8, 8)


def test_run_chart_signals_on_a_long_run_and_on_few_crossings_and_reads_the_side():
    before = np.tile(
        np.array([[0.0, 2.0] * 6]), (4, 1)
    )  # median 1, 11 crossings in 12 weeks
    after = np.array(
        [
            [0.0, 2.0, 0.0, 2.0, 0.0, 2.0, 0.0, 2.0],  # keeps crossing: no signal
            [0.0]
            * 8,  # a run of 8 below (longer than 7 of 20), more weeks on the better side
            [2.0] * 8,  # a run of 8 above (with the last week before, 9)
            [
                0.0,
                0.0,
                1.0,
                1.0,
                2.0,
                2.0,
                2.0,
                2.0,
            ],  # two weeks on the median are not counted
        ]
    )
    better, worse = rd.run_chart(before, after)
    assert better.tolist() == [False, True, False, False]
    assert worse.tolist() == [False, False, True, False]
    # few crossings without a long run: 20 useful weeks in blocks cross 4 times, fewer than 6
    blocks = np.array([[0.0] * 5 + [2.0] * 5 + [0.0, 2.0]])
    better, worse = rd.run_chart(
        blocks, np.array([[2.0, 2.0, 2.0, 0.0, 0.0, 0.0, 0.0, 0.0]])
    )
    assert (better[0], worse[0]) == (True, False)


def test_cusum_is_the_tabular_form_worked_by_hand():
    z = np.array([[1.0, 2.0, -0.2, -3.0, -1.0]])
    low, high = rd.cusum(z, k=0.5)
    assert high[0].tolist() == pytest.approx([0.5, 2.0, 1.3, 0.0, 0.0])
    assert low[0].tolist() == pytest.approx([0.0, 0.0, 0.0, 2.5, 3.0])
    low2, high2 = rd.cusum(z[:, 2:], k=0.5, start=(low[:, 1], high[:, 1]))
    assert high2[0].tolist() == pytest.approx([1.3, 0.0, 0.0])
    assert low2[0].tolist() == pytest.approx([0.0, 2.5, 3.0])


def test_ewma_starts_at_the_centre_and_weights_the_newest_week_by_lambda():
    e = rd.ewma(np.array([[1.0, 1.0, -2.0]]), 0.2)
    assert e[0].tolist() == pytest.approx([0.2, 0.36, 0.2 * -2.0 + 0.8 * 0.36])


def test_t_critical_values_are_the_tabled_ones():
    assert rd.t_critical(16) == pytest.approx(2.1199, abs=2e-4)
    assert rd.t_critical(34) == pytest.approx(2.0322, abs=2e-4)
    assert rd.t_two_sided_p(np.array([2.1199]), 16)[0] == pytest.approx(0.05, abs=2e-5)


def design(n, n_before):
    """Turner et al. (2021), equation 1: level, slope, change of level at the start, change of slope after it."""
    t = np.arange(1.0, n + 1)
    after = (t > n_before).astype(float)
    return np.column_stack((np.ones(n), t, after, (t - n_before - 1) * after))


def gls(y, x, rho):
    """Generalised least squares by the matrix formula, errors first-order autoregressive with correlation rho."""
    n = len(y)
    v = rho ** np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
    vi = np.linalg.inv(v)
    cov = np.linalg.inv(x.T @ vi @ x)
    beta = cov @ x.T @ vi @ y
    r = y - x @ beta
    s2 = r @ vi @ r / (n - x.shape[1])
    restricted = -0.5 * (
        (n - x.shape[1]) * math.log(s2)
        + np.linalg.slogdet(v)[1]
        + np.linalg.slogdet(x.T @ vi @ x)[1]
    )
    return beta, np.sqrt(s2 * np.diag(cov)), restricted


def test_ols_regression_is_least_squares_on_the_segmented_design():
    y = arbitrary(50, 20, 4)
    y[:, 12:] -= 1.0
    got = rd.regression(y, 12, "ols")
    for i in (0, 17, 49):
        beta, se, _ = gls(y[i], design(20, 12), 0.0)
        assert got["level"][i] == pytest.approx(beta[2])
        assert got["se"][i] == pytest.approx(se[2])
    assert got["converged"].all()


def test_prais_winsten_stops_at_its_own_lag_1_correlation():
    y = arbitrary(50, 38, 5)
    got = rd.regression(y, 26, "prais-winsten")
    x = design(38, 26)
    for i in np.flatnonzero(got["converged"])[:5]:
        beta, se, _ = gls(y[i], x, got["rho"][i])
        assert got["level"][i] == pytest.approx(beta[2], abs=1e-8)
        assert got["se"][i] == pytest.approx(se[2], abs=1e-8)
        r = y[i] - x @ beta
        assert (r[1:] @ r[:-1]) / (r @ r) == pytest.approx(got["rho"][i], abs=2e-3)
    assert got["converged"].sum() >= 45


def test_restricted_maximum_likelihood_finds_the_maximum_between_minus_and_plus_0_99():
    y = arbitrary(6, 20, 6)
    got = rd.regression(y, 12, "reml")
    x, grid = design(20, 12), np.arange(-0.99, 0.99001, 0.001)
    for i in range(6):
        likelihood = np.array([gls(y[i], x, r)[2] for r in grid])
        assert got["rho"][i] == pytest.approx(grid[likelihood.argmax()], abs=1.5e-3)
        beta, se, _ = gls(y[i], x, got["rho"][i])
        assert got["level"][i] == pytest.approx(beta[2], abs=1e-8)
        assert got["se"][i] == pytest.approx(se[2], abs=1e-8)


def test_restricted_maximum_likelihood_flags_a_maximum_at_an_end_of_the_interval():
    wave = np.array([[1.0, -1.0] * 10, [1.0, -1.0] * 10]) * np.linspace(1, 1.2, 20)
    wave[1] = arbitrary(1, 20, 7)[0]  # an ordinary window beside it
    got = rd.regression(wave, 12, "reml")
    assert got["at_end"].tolist() == [True, False]
    assert got["rho"][0] == pytest.approx(-0.99, abs=1e-5)
    assert not rd.regression(wave, 12, "ols")["at_end"].any()


@pytest.mark.parametrize("method", ["ols", "prais-winsten", "reml"])
def test_a_step_at_the_start_moves_the_change_of_level_by_the_step_and_nothing_else(
    method,
):
    y = arbitrary(40, 20, 8)
    moved = y.copy()
    moved[:, 12:] -= 0.75
    a, b = rd.regression(y, 12, method), rd.regression(moved, 12, method)
    assert b["level"] == pytest.approx(a["level"] - 0.75, abs=1e-7)
    assert b["se"] == pytest.approx(a["se"], abs=1e-7)
    assert b["rho"] == pytest.approx(a["rho"], abs=1e-7)


# 3. The row programs: the fast version of a selection or a claim against the plain one
def test_the_quantity_a_reading_compares_gives_the_claim_at_its_own_setting():
    import other_readings as o

    y = arbitrary(1500, 20, 9)
    y[:, 12:] += np.linspace(-2, 2, len(y))[:, None]
    q = o.quantities(y[:, :12], y[:, 12:])
    for name in (o.TWO_LINE, o.LIMITS):
        better, worse = o.claim(q, *o.own_settings(20)[name])
        assert (better == q["fixed"][name][0]).all() and (
            worse == q["fixed"][name][1]
        ).all()
    centre, sigma = rd.centre_sigma(y[:, :12])
    z = (y[:, 12:] - centre[:, None]) / sigma[:, None]
    low, high = rd.cusum(z, k=0.5)
    better, worse = o.claim(q, "cusum", 4.0)
    assert (better == (low > 4).any(axis=1)).all() and (
        worse == (high > 4).any(axis=1)
    ).all()
    e = rd.ewma(z, 0.3)
    better, worse = o.claim(q, "ewma, lambda 0.3", 3.0)
    limit = 3 * (0.3 / 1.7) ** 0.5
    assert (better == (e < -limit).any(axis=1)).all() and (
        worse == (e > limit).any(axis=1)
    ).all()
    fit = rd.regression(y, 12, "ols")
    better, worse = o.claim(q, *o.own_settings(20)[o.OLS])
    t = fit["level"] / fit["se"]
    assert (better == (t < -rd.t_critical(16))).all() and (
        worse == (t > rd.t_critical(16))
    ).all()
    assert 0 < better.sum() < len(y)


def test_the_setting_nearest_to_five_percent_leaves_one_window_in_twenty_claiming():
    import other_readings as o

    y = arbitrary(2000, 20, 10)
    q = o.quantities(
        y[:, :12], y[:, 12:], o.fit_all(y[:, :12], y[:, 12:], ("ols", "reml"))
    )
    for name in o.MATCHED:
        better, worse = o.claim(q, name, o.matched_setting(q, name))
        assert (better | worse)[q["read"]].sum() == round(0.05 * q["read"].sum())


def test_the_shapes_of_row_b5_are_the_declared_ones():
    import other_readings as o

    assert o.late(8).tolist() == [0, 0, 0, 0, 1.5, 1.5, 1.5, 1.5]
    fading = o.fading(12)
    assert fading[0] == 1.5 and fading[4] == 0.75
    assert round(fading[7], 2) == 0.45 and round(fading[11], 2) == 0.22


def test_the_step_reached_is_read_off_a_straight_line_between_steps():
    import other_readings as o

    shares = [0.0, 0.2, 0.6, 0.9] + [1.0] * 9
    assert o.step_reached(shares, 0.5) == "0.438"  # between 0.25 (0.2) and 0.50 (0.6)
    assert o.step_reached(shares, 0.8) == "0.667"  # between 0.50 (0.6) and 0.75 (0.9)
    assert o.step_reached([0.1] * 13, 0.5) == "over 3"


@pytest.mark.parametrize("before,after", [(26, 12), (16, 8)])
def test_the_selections_of_row_b7_on_many_stretches_equal_those_on_one(before, after):
    import past_start as ps

    y = arbitrary(600, before + 51 + after, 11)
    many = ps.starts_of_many(y, before, after)
    seen = set()
    for i, row in enumerate(y):
        one = ps.starts_of(list(row), before, after)
        assert tuple(-1 if s is None else s for s in one) == tuple(
            int(m[i]) for m in many
        )
        seen.update(k for k in (0, 1) if one[k] is None)
    assert seen == {0, 1}  # both selections sometimes find no start


def test_the_readings_of_row_b7_on_many_windows_equal_the_note_s_functions():
    import past_start as ps

    y = arbitrary(800, 24, 12)
    y[:, 16:] += np.linspace(-2, 2, len(y))[:, None]
    many = ps.readings_of_many(y[:, :16], y[:, 16:])
    for i, row in enumerate(y):
        one = ps.readings_of_one(list(row[:16]), list(row[16:]))
        for name in ps.READINGS:
            assert (many[name][0][i], many[name][1][i]) == one[name][:2], name
            if many[name][2] is not None:
                assert many[name][2][i] == one[name][2]


def test_a_regression_that_did_not_converge_claims_nothing_and_is_counted():
    import other_readings as o

    wave = np.array([[1.0, -1.0] * 10, [1.0, -1.0] * 10]) * np.linspace(1, 1.2, 20)
    wave[1] = arbitrary(1, 20, 7)[0]
    q = o.quantities(wave[:, :12], wave[:, 12:])
    assert q["failed"][o.REML].tolist() == [True, False]
    assert q["failed"][o.REML_KEPT].tolist() == [False, False]
    assert q["failed"][o.OLS].dtype == bool and not q["failed"][o.OLS].any()
    better, worse = o.claim(q, o.REML, 0.0)
    assert not better[0] and not worse[0] and (better[1] or worse[1])


# 4. Windows with no spread, which only the public sets can hold
def test_a_month_equal_to_a_flat_record_is_not_a_month_over_the_threshold():
    import past_start as ps

    flat = [0.0] * 16 + [0.0] * 51 + [1.0] * 8
    assert ps.starts_of(flat, 16, 8)[1] is None
    assert ps.starts_of_many(np.array([flat]), 16, 8)[1][0] == -1
    risen = [0.0] * 20 + [
        1.0
    ] * 55  # the four weeks before week 21 hold the first week above a flat record
    assert ps.starts_of(risen, 16, 8)[1] == 21
    assert ps.starts_of_many(np.array([risen]), 16, 8)[1][0] == 21


def test_with_no_spread_before_any_week_off_the_centre_is_a_signal_and_a_week_on_it_is_not():
    import other_readings as o

    before = np.ones((3, 12))
    after = np.array(
        [
            [
                1.0,
                1.0,
                0.9,
                0.9,
                0.8,
                0.9,
                0.9,
                0.8,
            ],  # starts on the centre, then lower
            [1.0] * 8,  # stays on the centre
            [1.0, 1.1, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0],  # one week higher
        ]
    )
    claims = o.own_claims(o.quantities(before, after))
    for name in (
        "cusum, h 4",
        "cusum, h 5",
        "ewma, lambda 0.2",
        "ewma, lambda 0.3",
        o.LIMITS,
    ):
        assert claims[name][0].tolist() == [True, False, False], name
        assert claims[name][1].tolist() == [False, False, True], name


def test_a_window_the_model_fits_exactly_is_not_converged_and_claims_nothing():
    exact = np.array([[0.0] * 20, [1.0] * 20, [3.0] * 12 + [5.0] * 8])
    for method in ("ols", "prais-winsten", "reml"):
        assert not rd.regression(exact, 12, method)["converged"].any(), method


# 5. Totals that are equal in exact arithmetic (found after the first run; rule 5 of the declaration).
#    The note's selection was corrected on 31 December 2026: exact totals, the earlier of two equal starts.
def test_equal_totals_give_the_earlier_start_in_the_note_and_here():
    from random import Random

    import past_start as ps
    import study as st

    # the same three values early and late: the late run is not worse, so (a) finds no start
    stretch = [0.0] * 75
    stretch[0:3], stretch[20:23] = [0.3, 0.2, 0.1], [0.1, 0.2, 0.3]
    assert ps.starts_of(stretch, 16, 8)[0] is None
    # two possible starts with totals equal in exact arithmetic and unequal when added left to right
    # (0.1 + 0.2 + 0.3 is then 0.6000000000000001 and 0.3 + 0.2 + 0.1 is 0.6): the earlier is taken
    stretch = [0.0] * 75
    stretch[20:23], stretch[40:43] = [0.3, 0.2, 0.1], [0.1, 0.2, 0.3]
    assert ps.note_start(stretch, 16, 8) == 23
    assert ps.starts_of(stretch, 16, 8)[2] == 23
    assert st.worst_start(stretch, 16, 8, Random(0))[1] == 23
