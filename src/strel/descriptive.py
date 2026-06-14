"""Descriptive statistics from sample data (CIV563D Module 1).

These mirror the hand calculations in Module 1: characterising *aleatory*
uncertainty with the sample mean/variance/standard deviation/COV, and *epistemic*
uncertainty with the sampling error of the mean. Histograms reproduce the
frequency tables (annual extreme wind gusts, rainfall intensity, etc.).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Sequence

import numpy as np

__all__ = [
    "SampleStats",
    "describe",
    "sample_mean",
    "sample_variance",
    "sample_std",
    "coefficient_of_variation",
    "sampling_error",
    "skewness_coefficient",
    "kurtosis_coefficient",
    "frequency_table",
]


def _asarray(data: Sequence[float]) -> np.ndarray:
    a = np.asarray(data, dtype=float).ravel()
    if a.size == 0:
        raise ValueError("data must contain at least one observation")
    return a


def sample_mean(data: Sequence[float]) -> float:
    r"""Sample mean :math:`\bar x = \frac1n \sum x_i`."""
    return float(np.mean(_asarray(data)))


def sample_variance(data: Sequence[float], ddof: int = 1) -> float:
    r"""Sample variance.

    ``ddof=1`` (default) gives the **unbiased** estimator with the ``n-1``
    denominator used throughout Module 1; ``ddof=0`` gives the population form.
    """
    a = _asarray(data)
    if a.size <= ddof:
        raise ValueError("not enough observations for the requested ddof")
    return float(np.var(a, ddof=ddof))


def sample_std(data: Sequence[float], ddof: int = 1) -> float:
    """Sample standard deviation (square root of :func:`sample_variance`)."""
    return float(np.sqrt(sample_variance(data, ddof=ddof)))


def coefficient_of_variation(data: Sequence[float], ddof: int = 1) -> float:
    r"""Coefficient of variation :math:`\delta = s / \bar x` (dimensionless)."""
    m = sample_mean(data)
    if m == 0:
        return float("nan")
    return sample_std(data, ddof=ddof) / m


def sampling_error(data: Sequence[float], ddof: int = 1) -> float:
    r"""Standard error of the mean :math:`s / \sqrt{n}`.

    Module 1 treats this as a contributor to *epistemic* uncertainty: it
    measures how well the sample pins down the central value, and shrinks as more
    data are collected.
    """
    a = _asarray(data)
    return sample_std(a, ddof=ddof) / np.sqrt(a.size)


def skewness_coefficient(data: Sequence[float]) -> float:
    r"""Dimensionless skewness coefficient :math:`\theta = E[(X-\mu)^3]/\sigma^3`.

    Uses the population third central moment (``ddof=0``), consistent with the
    discrete-data calculation in Module 3, Example 3.7.
    """
    a = _asarray(data)
    m = a.mean()
    s = a.std(ddof=0)
    if s == 0:
        return float("nan")
    return float(np.mean((a - m) ** 3) / s**3)


def kurtosis_coefficient(data: Sequence[float], excess: bool = False) -> float:
    r"""Kurtosis :math:`E[(X-\mu)^4]/\sigma^4` (the fourth standardised moment).

    With ``excess=True`` the normal-distribution baseline of 3 is subtracted.
    """
    a = _asarray(data)
    m = a.mean()
    s = a.std(ddof=0)
    if s == 0:
        return float("nan")
    k = float(np.mean((a - m) ** 4) / s**4)
    return k - 3.0 if excess else k


@dataclass
class SampleStats:
    """Bundle of descriptive statistics for a data set (Module 1)."""

    n: int
    mean: float
    variance: float
    std: float
    cov: float
    sampling_error: float
    minimum: float
    maximum: float
    median: float
    skewness: float
    kurtosis: float

    def __str__(self) -> str:  # pragma: no cover - cosmetic
        return (
            f"n               = {self.n}\n"
            f"mean            = {self.mean:.4g}\n"
            f"variance (n-1)  = {self.variance:.4g}\n"
            f"std dev         = {self.std:.4g}\n"
            f"c.o.v.          = {self.cov:.4g}\n"
            f"sampling error  = {self.sampling_error:.4g}\n"
            f"min / max       = {self.minimum:.4g} / {self.maximum:.4g}\n"
            f"median          = {self.median:.4g}\n"
            f"skewness coeff. = {self.skewness:.4g}\n"
            f"kurtosis        = {self.kurtosis:.4g}"
        )

    def as_dict(self) -> dict:
        return self.__dict__.copy()


def describe(data: Sequence[float], ddof: int = 1) -> SampleStats:
    """Compute the full Module 1 descriptive-statistics summary for ``data``."""
    a = _asarray(data)
    return SampleStats(
        n=int(a.size),
        mean=sample_mean(a),
        variance=sample_variance(a, ddof=ddof),
        std=sample_std(a, ddof=ddof),
        cov=coefficient_of_variation(a, ddof=ddof),
        sampling_error=sampling_error(a, ddof=ddof),
        minimum=float(a.min()),
        maximum=float(a.max()),
        median=float(np.median(a)),
        skewness=skewness_coefficient(a),
        kurtosis=kurtosis_coefficient(a),
    )


@dataclass
class FrequencyTable:
    """Histogram / frequency table as in Module 1, Tables 2 and 4."""

    edges: np.ndarray
    counts: np.ndarray
    fractions: np.ndarray

    @property
    def midpoints(self) -> np.ndarray:
        return 0.5 * (self.edges[:-1] + self.edges[1:])

    def rows(self):
        """Yield ``(low, high, count, fraction)`` tuples for tabulation."""
        for i, c in enumerate(self.counts):
            yield (self.edges[i], self.edges[i + 1], int(c), float(self.fractions[i]))


def frequency_table(
    data: Sequence[float],
    bins=10,
    range: Optional[tuple] = None,
) -> FrequencyTable:
    """Build a frequency table (counts and fraction-of-total) from ``data``.

    ``bins`` accepts the same values as :func:`numpy.histogram` (an int count or
    an explicit sequence of bin edges, e.g. ``[10, 15, 20, 25, ...]``).
    """
    a = _asarray(data)
    counts, edges = np.histogram(a, bins=bins, range=range)
    fractions = counts / a.size
    return FrequencyTable(edges=edges, counts=counts, fractions=fractions)
