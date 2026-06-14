"""Module 1 - descriptive statistics."""
import numpy as np
import pytest

import strel
from strel import data


def test_describe_basic():
    s = strel.describe([2, 4, 4, 4, 5, 5, 7, 9])
    assert s.n == 8
    assert s.mean == pytest.approx(5.0)
    # unbiased (n-1) variance
    assert s.variance == pytest.approx(32 / 7)
    assert s.std == pytest.approx(np.sqrt(32 / 7))


def test_cov_and_sampling_error():
    x = [10.0, 12.0, 14.0, 16.0, 18.0]
    s = strel.describe(x)
    assert s.cov == pytest.approx(s.std / s.mean)
    assert s.sampling_error == pytest.approx(s.std / np.sqrt(5))


def test_deflection_ratios_match_module1_stats():
    # reconstructed to reproduce the reported bias factor and dispersion
    r = data.deflection_ratios()
    s = strel.describe(r)
    assert s.mean == pytest.approx(1.06, abs=1e-9)
    assert s.std == pytest.approx(0.084, abs=2e-3)
    assert s.cov == pytest.approx(0.079, abs=2e-3)


def test_wind_gusts_dataset():
    g = data.wind_gusts()
    assert g.size == 51            # 1961-2011 inclusive
    assert g.max() == 50.0         # the 1995 outlier gust
    assert g.min() == 10.0


def test_frequency_table_fractions_sum_to_one():
    g = data.wind_gusts()
    ft = strel.frequency_table(g, bins=[10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
    assert ft.counts.sum() == g.size
    assert ft.fractions.sum() == pytest.approx(1.0)


def test_skewness_sign():
    # right tail heavier -> positive skew
    right = [1, 1, 1, 2, 2, 3, 10]
    assert strel.skewness_coefficient(right) > 0
