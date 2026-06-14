"""Reliability solver - MVFOSM / FORM / Monte Carlo cross-checks."""
import numpy as np
import pytest

import strel


def g_rs(r, s):
    """Classic resistance - load limit state."""
    return r - s


def test_rs_closed_form():
    # R ~ N(100,15), S ~ N(50,10): beta = 50/sqrt(15^2+10^2)
    beta = strel.rs_reliability_index(100, 15, 50, 10)
    assert beta == pytest.approx(50 / np.hypot(15, 10))  # ~2.7735
    assert float(strel.Phi(-beta)) == pytest.approx(0.00277, abs=1e-4)


def test_form_matches_closed_form_normal():
    R = strel.Normal(100, 15)
    S = strel.Normal(50, 10)
    res = strel.form(g_rs, [R, S], names=["R", "S"])
    beta_exact = strel.rs_reliability_index(100, 15, 50, 10)
    assert res.converged
    assert res.beta == pytest.approx(beta_exact, abs=1e-4)
    assert res.pf == pytest.approx(float(strel.Phi(-beta_exact)), abs=1e-6)
    # design point lies on g = 0
    r_star, s_star = res.design_point
    assert g_rs(r_star, s_star) == pytest.approx(0.0, abs=1e-4)


def test_mvfosm_linear_equals_form():
    R = strel.Normal(100, 15)
    S = strel.Normal(50, 10)
    mv = strel.mvfosm(g_rs, [R, S])
    fo = strel.form(g_rs, [R, S])
    # for a linear limit state with normals, the two agree exactly
    assert mv.beta == pytest.approx(fo.beta, abs=1e-4)


def test_form_nonnormal_lognormal_resistance():
    # lognormal resistance, normal load - FORM should match Monte Carlo well
    R = strel.LogNormal.from_moments(mean=100, std=20)
    S = strel.Normal(50, 10)
    fo = strel.form(g_rs, [R, S], names=["R", "S"])
    mc = strel.monte_carlo(g_rs, [R, S], n_samples=400_000, seed=1)
    assert fo.converged
    assert fo.beta == pytest.approx(mc.beta, abs=0.15)


def test_monte_carlo_matches_closed_form():
    R = strel.Normal(100, 15)
    S = strel.Normal(50, 10)
    mc = strel.monte_carlo(g_rs, [R, S], n_samples=500_000, seed=42)
    beta_exact = strel.rs_reliability_index(100, 15, 50, 10)
    assert mc.beta == pytest.approx(beta_exact, abs=0.1)
    assert mc.extra["failures"] > 0


def test_sensitivity_factors_sum_to_one():
    R = strel.Normal(100, 15)
    S = strel.Normal(50, 10)
    res = strel.form(g_rs, [R, S], names=["R", "S"])
    sens = res.sensitivity()
    assert sum(sens.values()) == pytest.approx(1.0, abs=1e-6)
    # the load (S) and resistance (R) have opposite-signed alphas
    assert res.alpha[0] * res.alpha[1] < 0


def test_nonlinear_limit_state():
    # g = R - a*S^2 style nonlinearity; FORM should still converge & ~ MC
    R = strel.Normal(200, 20)
    S = strel.Normal(8, 1.5)

    def g(r, s):
        return r - 2.0 * s**2

    fo = strel.form(g, [R, S])
    mc = strel.monte_carlo(g, [R, S], n_samples=400_000, seed=7)
    assert fo.converged
    assert fo.beta == pytest.approx(mc.beta, abs=0.2)
