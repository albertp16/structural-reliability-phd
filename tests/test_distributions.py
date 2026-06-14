"""Module 3 - analytical distributions, checked against worked examples."""
import math

import pytest

import strel
from strel import Phi, inv_Phi


def test_standard_normal_table_values():
    # Module 3 standard-normal table spot checks
    assert float(Phi(0.0)) == pytest.approx(0.5)
    assert float(Phi(1.0)) == pytest.approx(0.841344746, abs=1e-7)
    assert float(Phi(2.0)) == pytest.approx(0.977249868, abs=1e-7)
    assert float(inv_Phi(0.9)) == pytest.approx(1.28155, abs=1e-4)


def test_normal_one_two_three_sigma():
    d = strel.Normal(0, 1)
    assert d.prob_between(-1, 1) == pytest.approx(0.6827, abs=1e-3)
    assert d.prob_between(-2, 2) == pytest.approx(0.9545, abs=1e-3)
    assert d.prob_between(-3, 3) == pytest.approx(0.9973, abs=1e-3)


def test_example_3_9_normal_flooding():
    # N(1.2, 0.4) mgd, capacity 1.5 -> P(flood) = P(X > 1.5) ~ 0.227
    d = strel.Normal(1.2, 0.4)
    assert d.prob_greater(1.5) == pytest.approx(0.2266, abs=1e-3)
    # P(1.0 < X <= 1.6) ~ 0.533
    assert d.prob_between(1.0, 1.6) == pytest.approx(0.533, abs=1e-3)
    # 90th percentile drainage ~ 1.71 mgd
    assert d.percentile(0.90) == pytest.approx(1.71, abs=1e-2)


def test_example_3_12_lognormal_flooding():
    # same mean/std as 3.9 but lognormal -> P(flood) ~ 0.198, P(1.0,1.6] ~ 0.487
    d = strel.LogNormal.from_moments(mean=1.2, std=0.4)
    assert d.mean == pytest.approx(1.2, abs=1e-6)
    assert d.std == pytest.approx(0.4, abs=1e-6)
    assert d.prob_greater(1.5) == pytest.approx(0.198, abs=3e-3)
    # 90th percentile is internally consistent with the CDF
    p90 = d.percentile(0.90)
    assert d.cdf(p90) == pytest.approx(0.90, abs=1e-6)
    assert p90 == pytest.approx(1.73, abs=5e-2)


def test_lognormal_from_median_cov():
    # Example 3.13: median 6 months, cov 0.30
    d = strel.LogNormal.from_median_cov(median=6.0, cov=0.30)
    assert d.median == pytest.approx(6.0)
    assert d.lam == pytest.approx(math.log(6.0))


def test_example_3_6_binomial():
    # n=6 projects, p=0.6 completed on schedule
    b = strel.Binomial(6, 0.6)
    assert b.mean == pytest.approx(3.6)
    assert b.var == pytest.approx(1.44)
    assert b.std == pytest.approx(1.2)
    assert b.pmf(4) == pytest.approx(0.311, abs=1e-3)
    assert b.mode == 4


def test_example_3_20_poisson():
    # average 4 rainstorms/year
    p = strel.Poisson(4)
    assert p.pmf(0) == pytest.approx(0.0183, abs=1e-4)
    assert p.pmf(4) == pytest.approx(0.1954, abs=1e-4)
    assert p.prob_greater(1) == pytest.approx(0.908, abs=1e-3)  # P(X >= 2)
    assert p.mean == pytest.approx(p.var)  # Poisson property


def test_poisson_from_rate():
    # 60 cars/hr making left turns, P over a 10-min window has mean 10
    p = strel.Poisson.from_rate(rate=60, t=10 / 60)
    assert p.mean == pytest.approx(10.0)


def test_exponential_mean_life():
    # Module 3, Example 3.3/3.5: mean life = 1/rate
    e = strel.Exponential(rate=0.5)
    assert e.mean == pytest.approx(2.0)
    assert e.cdf(0) == pytest.approx(0.0)


def test_uniform_example_3_2():
    # load placed uniformly on a 10 m beam; P(2 < X <= 5) = 0.3
    u = strel.Uniform(0, 10)
    assert u.prob_between(2, 5) == pytest.approx(0.3)
    assert u.mean == pytest.approx(5.0)


def test_distribution_repr_and_summary():
    d = strel.Normal(1.2, 0.4)
    assert "Normal" in repr(d)
    s = d.summary()
    assert s["mean"] == pytest.approx(1.2)
    assert s["cov"] == pytest.approx(0.4 / 1.2)
