"""Analytical probability distributions (CIV563D Module 3).

Every distribution exposes a common, teaching-friendly interface so the same
code drives the notebooks, the Streamlit dashboard, and the reliability solver:

    d = Normal(mu=1.2, sigma=0.4)
    d.pdf(1.5), d.cdf(1.5), d.ppf(0.9)
    d.mean, d.std, d.var, d.cov, d.median
    d.prob_less(1.5), d.prob_greater(1.5), d.prob_between(1.0, 1.6)
    d.rvs(1000, rng=...)              # random samples

Continuous distributions additionally support ``ppf`` (inverse CDF), which the
FORM solver relies on to transform to/from standard-normal space.

The parameterisations follow Ang & Tang, *Probability Concepts in Engineering*,
the reference text for the course.
"""
from __future__ import annotations

from math import erf, exp, log, pi, sqrt
from typing import Optional

import numpy as np
from scipy import stats

__all__ = [
    "Distribution",
    "Normal",
    "LogNormal",
    "Uniform",
    "Exponential",
    "Triangular",
    "Bernoulli",
    "Binomial",
    "Poisson",
    "Phi",
    "phi",
    "inv_Phi",
    "standard_normal_table",
]

SQRT_2PI = sqrt(2.0 * pi)


# --------------------------------------------------------------------------- #
# Standard normal helpers
# --------------------------------------------------------------------------- #
def phi(z: float) -> float:
    """Standard normal probability density function, :math:`\\phi(z)`."""
    z = np.asarray(z, dtype=float)
    return np.exp(-0.5 * z * z) / SQRT_2PI


def Phi(z):
    """Standard normal CDF :math:`\\Phi(z)` using the error function.

    Vectorised over array-like ``z``.
    """
    z = np.asarray(z, dtype=float)
    return 0.5 * (1.0 + np.vectorize(erf)(z / sqrt(2.0)))


def inv_Phi(p):
    """Inverse standard normal CDF :math:`\\Phi^{-1}(p)` (the ``z`` of a quantile)."""
    return stats.norm.ppf(p)


def standard_normal_table(zmax: float = 3.49, step: float = 0.1):
    """Return ``(z, Phi(z))`` columns reproducing the Module 3 standard-normal table."""
    z = np.round(np.arange(0.0, zmax + 1e-9, step), 2)
    return z, Phi(z)


# --------------------------------------------------------------------------- #
# Base class
# --------------------------------------------------------------------------- #
class Distribution:
    """Common interface shared by every distribution in :mod:`strel`.

    Subclasses wrap a ``scipy.stats`` frozen distribution in ``self._d`` and set
    ``self.kind`` to ``"continuous"`` or ``"discrete"``.
    """

    kind: str = "continuous"
    _d: "stats.rv_frozen"

    # -- moments ----------------------------------------------------------- #
    @property
    def mean(self) -> float:
        return float(self._d.mean())

    @property
    def var(self) -> float:
        return float(self._d.var())

    @property
    def std(self) -> float:
        return float(self._d.std())

    @property
    def cov(self) -> float:
        """Coefficient of variation, :math:`\\sigma/\\mu` (dimensionless dispersion)."""
        m = self.mean
        return float("nan") if m == 0 else self.std / m

    @property
    def median(self) -> float:
        return float(self._d.median())

    @property
    def skewness(self) -> float:
        return float(self._d.stats(moments="s"))

    @property
    def kurtosis(self) -> float:
        """Excess kurtosis (0 for a normal distribution)."""
        return float(self._d.stats(moments="k"))

    # -- density / mass ---------------------------------------------------- #
    def pdf(self, x):
        """Probability *density* (continuous distributions)."""
        if self.kind != "continuous":
            raise AttributeError(f"{type(self).__name__} is discrete; use pmf().")
        return self._d.pdf(x)

    def pmf(self, k):
        """Probability *mass* (discrete distributions)."""
        if self.kind != "discrete":
            raise AttributeError(f"{type(self).__name__} is continuous; use pdf().")
        return self._d.pmf(k)

    def density(self, x):
        """pdf for continuous, pmf for discrete - whichever applies."""
        return self.pmf(x) if self.kind == "discrete" else self.pdf(x)

    # -- distribution ------------------------------------------------------ #
    def cdf(self, x):
        return self._d.cdf(x)

    def sf(self, x):
        """Survival function ``P(X > x) = 1 - cdf(x)``."""
        return self._d.sf(x)

    def ppf(self, p):
        """Inverse CDF (quantile / percent-point function)."""
        return self._d.ppf(p)

    # -- convenience probabilities ---------------------------------------- #
    def prob_less(self, x) -> float:
        """``P(X <= x)``."""
        return float(self.cdf(x))

    def prob_greater(self, x) -> float:
        """``P(X > x)``."""
        return float(self.sf(x))

    def prob_between(self, a, b) -> float:
        """``P(a < X <= b) = Phi/F(b) - Phi/F(a)``."""
        return float(self.cdf(b) - self.cdf(a))

    def percentile(self, p) -> float:
        """Value of the variate at cumulative probability ``p`` (e.g. ``0.90``)."""
        return float(self.ppf(p))

    # -- sampling ---------------------------------------------------------- #
    def rvs(self, size=1, rng: Optional[np.random.Generator] = None):
        if rng is not None:
            return self._d.rvs(size=size, random_state=rng)
        return self._d.rvs(size=size)

    # -- plotting support -------------------------------------------------- #
    def support(self, n: float = 4.0):
        """A sensible plotting range ``(lo, hi)`` for this distribution."""
        lo = self._d.ppf(0.001)
        hi = self._d.ppf(0.999)
        if not np.isfinite(lo):
            lo = self.mean - n * self.std
        if not np.isfinite(hi):
            hi = self.mean + n * self.std
        return float(lo), float(hi)

    def summary(self) -> dict:
        out = {
            "distribution": type(self).__name__,
            "params": self.params,
            "mean": self.mean,
            "std": self.std,
            "var": self.var,
            "cov": self.cov,
        }
        try:
            out["median"] = self.median
        except Exception:  # pragma: no cover - some discrete medians
            pass
        return out

    params: dict = {}

    def __repr__(self) -> str:
        kv = ", ".join(f"{k}={v:g}" for k, v in self.params.items())
        return f"{type(self).__name__}({kv})"


# --------------------------------------------------------------------------- #
# Continuous distributions
# --------------------------------------------------------------------------- #
class Normal(Distribution):
    """Gaussian / normal distribution ``N(mu, sigma)`` (Module 3)."""

    kind = "continuous"

    def __init__(self, mu: float, sigma: float):
        if sigma <= 0:
            raise ValueError("sigma must be positive")
        self.mu = float(mu)
        self.sigma = float(sigma)
        self._d = stats.norm(loc=mu, scale=sigma)
        self.params = {"mu": self.mu, "sigma": self.sigma}

    @classmethod
    def from_cov(cls, mean: float, cov: float) -> "Normal":
        """Build from a mean and a coefficient of variation."""
        return cls(mean, cov * mean)


class LogNormal(Distribution):
    """Lognormal distribution parameterised by ``lambda`` (mean of ``ln X``)
    and ``zeta`` (std of ``ln X``), exactly as in Module 3.

    Use the constructors :meth:`from_moments` or :meth:`from_median_cov` when you
    have the natural-space moments instead.
    """

    kind = "continuous"

    def __init__(self, lam: float, zeta: float):
        if zeta <= 0:
            raise ValueError("zeta must be positive")
        self.lam = float(lam)
        self.zeta = float(zeta)
        # scipy lognorm: shape s = zeta, scale = exp(lambda) = median
        self._d = stats.lognorm(s=zeta, scale=exp(lam))
        self.params = {"lambda": self.lam, "zeta": self.zeta}

    @classmethod
    def from_moments(cls, mean: float, std: float) -> "LogNormal":
        r"""Build from natural-space mean and standard deviation.

        ``zeta^2 = ln(1 + (std/mean)^2)``  and  ``lambda = ln(mean) - zeta^2 / 2``.
        """
        cov = std / mean
        zeta = sqrt(log(1.0 + cov * cov))
        lam = log(mean) - 0.5 * zeta * zeta
        return cls(lam, zeta)

    @classmethod
    def from_cov(cls, mean: float, cov: float) -> "LogNormal":
        return cls.from_moments(mean, cov * mean)

    @classmethod
    def from_median_cov(cls, median: float, cov: float) -> "LogNormal":
        r"""Build from a median and a coefficient of variation.

        For the lognormal, ``lambda = ln(median)``; for small/moderate cov,
        ``zeta = sqrt(ln(1 + cov^2))``.
        """
        zeta = sqrt(log(1.0 + cov * cov))
        return cls(log(median), zeta)

    @property
    def median(self) -> float:  # exp(lambda); avoids scipy round-trip
        return exp(self.lam)


class Uniform(Distribution):
    """Continuous uniform distribution on ``(a, b]`` (Module 3, Example 3.2)."""

    kind = "continuous"

    def __init__(self, a: float, b: float):
        if b <= a:
            raise ValueError("require b > a")
        self.a = float(a)
        self.b = float(b)
        self._d = stats.uniform(loc=a, scale=b - a)
        self.params = {"a": self.a, "b": self.b}


class Exponential(Distribution):
    """Exponential distribution with rate ``nu`` (mean life ``1/nu``).

    Models the useful life of equipment in Module 3, Example 3.3.
    """

    kind = "continuous"

    def __init__(self, rate: float):
        if rate <= 0:
            raise ValueError("rate must be positive")
        self.rate = float(rate)
        self._d = stats.expon(scale=1.0 / rate)
        self.params = {"rate": self.rate}

    @classmethod
    def from_mean(cls, mean: float) -> "Exponential":
        return cls(1.0 / mean)


class Triangular(Distribution):
    """Triangular distribution on ``[a, b]`` with mode ``c`` (Module 3)."""

    kind = "continuous"

    def __init__(self, a: float, b: float, c: float):
        if not (a <= c <= b) or b <= a:
            raise ValueError("require a <= c <= b and b > a")
        self.a, self.b, self.c = float(a), float(b), float(c)
        cprime = (c - a) / (b - a)
        self._d = stats.triang(c=cprime, loc=a, scale=b - a)
        self.params = {"a": self.a, "b": self.b, "c": self.c}


# --------------------------------------------------------------------------- #
# Discrete distributions
# --------------------------------------------------------------------------- #
class Bernoulli(Distribution):
    """Bernoulli trial with success probability ``p`` (Module 3)."""

    kind = "discrete"

    def __init__(self, p: float):
        if not 0.0 <= p <= 1.0:
            raise ValueError("p must be in [0, 1]")
        self.p = float(p)
        self._d = stats.bernoulli(p)
        self.params = {"p": self.p}


class Binomial(Distribution):
    """Binomial distribution: ``x`` successes in ``n`` independent Bernoulli
    trials, each with success probability ``p`` (Module 3, Example 3.6)."""

    kind = "discrete"

    def __init__(self, n: int, p: float):
        if n < 0:
            raise ValueError("n must be non-negative")
        if not 0.0 <= p <= 1.0:
            raise ValueError("p must be in [0, 1]")
        self.n = int(n)
        self.p = float(p)
        self._d = stats.binom(n, p)
        self.params = {"n": self.n, "p": self.p}

    @property
    def mode(self) -> int:
        """Most probable number of successes, ``argmax_x p(x)``."""
        ks = np.arange(0, self.n + 1)
        return int(ks[np.argmax(self._d.pmf(ks))])


class Poisson(Distribution):
    """Poisson distribution with mean ``lam = nu * t`` (Module 3, Example 3.20).

    ``nu`` is the mean occurrence rate; ``t`` is the time/space interval.
    """

    kind = "discrete"

    def __init__(self, lam: float):
        if lam < 0:
            raise ValueError("lam must be non-negative")
        self.lam = float(lam)
        self._d = stats.poisson(lam)
        self.params = {"lambda": self.lam}

    @classmethod
    def from_rate(cls, rate: float, t: float = 1.0) -> "Poisson":
        """Build from an occurrence rate ``nu`` over an interval ``t``."""
        return cls(rate * t)
