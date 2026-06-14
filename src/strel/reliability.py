"""Structural reliability analysis - the open-source solver.

Given a *limit-state function* ``g(x_1, ..., x_n)`` that is positive in the safe
domain and negative in the failure domain, and a set of random variables, this
module estimates:

* the reliability (safety) index ``beta``;
* the probability of failure ``Pf = P(g < 0) ~ Phi(-beta)``;
* the design point (most probable point of failure) and the sensitivity /
  direction cosines ``alpha``.

Three classic methods are provided, in increasing order of generality:

================  =====================================================
Method            Use it when ...
================  =====================================================
:func:`mvfosm`    quick first estimate; linear-ish g, normal variables.
:func:`form`      the workhorse: Hasofer-Lind-Rackwitz-Fiessler (HL-RF),
                  handles non-linear g and non-normal variables.
:func:`monte_carlo`  ground truth / verification; any g, any variables.
================  =====================================================

The convention ``g > 0`` is safe follows Ang & Tang and most reliability texts.
A canonical example is the resistance-load problem ``g = R - S``.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, List, Optional, Sequence

import numpy as np
from scipy import stats

from .distributions import Distribution, Normal, Phi, inv_Phi

__all__ = [
    "ReliabilityResult",
    "mvfosm",
    "form",
    "monte_carlo",
    "rs_reliability_index",
]

LimitState = Callable[..., float]


@dataclass
class ReliabilityResult:
    """Outcome of a reliability analysis."""

    beta: float
    pf: float
    method: str
    design_point: Optional[np.ndarray] = None
    alpha: Optional[np.ndarray] = None
    var_names: Optional[List[str]] = None
    iterations: int = 0
    converged: bool = True
    extra: dict = field(default_factory=dict)

    def __str__(self) -> str:  # pragma: no cover - cosmetic
        lines = [
            f"method            : {self.method}",
            f"reliability index : beta = {self.beta:.4f}",
            f"prob. of failure  : Pf   = {self.pf:.4e}",
        ]
        if self.iterations:
            lines.append(f"iterations        : {self.iterations} "
                         f"({'converged' if self.converged else 'NOT converged'})")
        if self.design_point is not None:
            names = self.var_names or [f"x{i}" for i in range(len(self.design_point))]
            pt = ", ".join(f"{n}={v:.4g}" for n, v in zip(names, self.design_point))
            lines.append(f"design point      : {pt}")
        if self.alpha is not None:
            names = self.var_names or [f"x{i}" for i in range(len(self.alpha))]
            al = ", ".join(f"{n}={v:+.3f}" for n, v in zip(names, self.alpha))
            lines.append(f"sensitivity alpha : {al}")
        return "\n".join(lines)

    def sensitivity(self) -> dict:
        """Map variable name -> importance factor ``alpha_i^2`` (fractions sum to 1)."""
        if self.alpha is None:
            return {}
        names = self.var_names or [f"x{i}" for i in range(len(self.alpha))]
        return {n: float(a**2) for n, a in zip(names, self.alpha)}


# --------------------------------------------------------------------------- #
# Closed form: R - S with normal variables
# --------------------------------------------------------------------------- #
def rs_reliability_index(
    mean_R: float, std_R: float, mean_S: float, std_S: float, cov_RS: float = 0.0
) -> float:
    r"""Exact reliability index for the linear margin ``M = R - S`` with normal
    ``R`` and ``S``:

    .. math:: \beta = \frac{\mu_R - \mu_S}{\sqrt{\sigma_R^2 + \sigma_S^2 - 2\,\mathrm{cov}(R,S)}}
    """
    denom = np.sqrt(std_R**2 + std_S**2 - 2.0 * cov_RS)
    if denom == 0:
        raise ValueError("zero margin variance")
    return (mean_R - mean_S) / denom


# --------------------------------------------------------------------------- #
# Mean Value First Order Second Moment
# --------------------------------------------------------------------------- #
def mvfosm(
    g: LimitState,
    variables: Sequence[Distribution],
    names: Optional[Sequence[str]] = None,
    eps: float = 1e-6,
) -> ReliabilityResult:
    r"""Mean Value First Order Second Moment (MVFOSM) method.

    Linearises ``g`` about the mean vector and propagates first/second moments:

    .. math:: \beta = \frac{g(\mu)}{\sqrt{\sum_i (\partial g/\partial x_i)^2\,\sigma_i^2}}

    Fast but *not invariant* to how ``g`` is written; use :func:`form` for a
    rigorous answer. Assumes independent variables.
    """
    mu = np.array([v.mean for v in variables], dtype=float)
    sig = np.array([v.std for v in variables], dtype=float)
    g0 = float(g(*mu))
    grad = _gradient(g, mu, eps)
    var_g = float(np.sum((grad * sig) ** 2))
    if var_g == 0:
        raise ValueError("limit state has zero gradient variance at the mean")
    beta = g0 / np.sqrt(var_g)
    return ReliabilityResult(
        beta=float(beta),
        pf=float(Phi(-beta)),
        method="MVFOSM",
        var_names=list(names) if names else [f"x{i}" for i in range(len(variables))],
        extra={"g_at_mean": g0, "std_g": float(np.sqrt(var_g))},
    )


# --------------------------------------------------------------------------- #
# FORM: Hasofer-Lind with Rackwitz-Fiessler tail approximation
# --------------------------------------------------------------------------- #
def form(
    g: LimitState,
    variables: Sequence[Distribution],
    names: Optional[Sequence[str]] = None,
    tol: float = 1e-6,
    max_iter: int = 100,
    eps: float = 1e-6,
) -> ReliabilityResult:
    r"""First Order Reliability Method (HL-RF algorithm).

    Iterates in standard-normal ``u``-space to find the design point - the point
    on the limit-state surface ``g = 0`` closest to the origin - and returns
    ``beta = ||u*||`` with ``Pf = Phi(-beta)``. Non-normal variables are handled
    by the Rackwitz-Fiessler equivalent-normal ("normal tail") transformation,
    re-evaluated each iteration. Variables are assumed independent.
    """
    n = len(variables)
    var_names = list(names) if names else [f"x{i}" for i in range(n)]

    # start at the means -> u = 0
    x = np.array([v.mean for v in variables], dtype=float)
    u = np.zeros(n)
    beta = 0.0
    converged = False
    # g-tolerance scaled by the magnitude of g at the mean point
    g_scale = max(abs(float(g(*x))), 1.0)
    gtol = 1e-6 * g_scale

    for it in range(1, max_iter + 1):
        # equivalent-normal parameters at the current point x
        mu_eq, sig_eq = _equivalent_normal(variables, x)

        # map x -> u and evaluate g and its gradient in x-space
        u = (x - mu_eq) / sig_eq
        gx = float(g(*x))
        grad_x = _gradient(g, x, eps)

        # gradient in u-space (chain rule: dx_i/du_i = sig_eq_i)
        grad_u = grad_x * sig_eq
        norm_grad = np.linalg.norm(grad_u)
        if norm_grad == 0:
            raise ValueError("zero gradient encountered; check the limit-state function")

        # HL-RF recurrence:  u_{k+1} = [(grad_u . u - g) / |grad_u|^2] grad_u
        u_new = ((np.dot(grad_u, u) - gx) / norm_grad**2) * grad_u

        # back to x-space for the next equivalent-normal linearisation
        x = mu_eq + sig_eq * u_new

        beta_new = float(np.linalg.norm(u_new))
        if abs(beta_new - beta) <= tol and abs(gx) <= gtol:
            beta = beta_new
            u = u_new
            converged = True
            break
        beta = beta_new
        u = u_new

    # final design point and sensitivities
    mu_eq, sig_eq = _equivalent_normal(variables, x)
    design_point = x
    # alpha defined so that sum(alpha^2)=1; sign shows whether the variable is a
    # load (negative alpha) or a resistance (positive alpha) effect.
    grad_x = _gradient(g, design_point, eps)
    grad_u = grad_x * sig_eq
    nrm = np.linalg.norm(grad_u)
    alpha = -grad_u / nrm if nrm > 0 else np.zeros(n)

    return ReliabilityResult(
        beta=float(beta),
        pf=float(Phi(-beta)),
        method="FORM (HL-RF)",
        design_point=design_point,
        alpha=alpha,
        var_names=var_names,
        iterations=it,
        converged=converged,
        extra={"u_star": u},
    )


# --------------------------------------------------------------------------- #
# Monte Carlo simulation
# --------------------------------------------------------------------------- #
def monte_carlo(
    g: LimitState,
    variables: Sequence[Distribution],
    n_samples: int = 1_000_000,
    seed: Optional[int] = None,
    names: Optional[Sequence[str]] = None,
    batch: int = 200_000,
) -> ReliabilityResult:
    r"""Crude Monte Carlo estimate of the probability of failure.

    Draws ``n_samples`` independent realisations of the variables, counts the
    fraction with ``g < 0``, and reports ``Pf`` with its sampling coefficient of
    variation. ``beta`` is recovered as ``-Phi^{-1}(Pf)``. Sampling is batched to
    bound memory for large ``n_samples``.
    """
    rng = np.random.default_rng(seed)
    n = len(variables)
    var_names = list(names) if names else [f"x{i}" for i in range(n)]

    failures = 0
    drawn = 0
    while drawn < n_samples:
        m = min(batch, n_samples - drawn)
        cols = [v.rvs(m, rng=rng) for v in variables]
        gv = np.asarray(g(*cols), dtype=float)
        failures += int(np.count_nonzero(gv < 0))
        drawn += m

    pf = failures / n_samples
    if pf <= 0:
        beta = float("inf")
        cov_pf = float("nan")
    elif pf >= 1:
        beta = float("-inf")
        cov_pf = float("nan")
    else:
        beta = float(-inv_Phi(pf))
        cov_pf = float(np.sqrt((1 - pf) / (n_samples * pf)))  # c.o.v. of the estimate

    return ReliabilityResult(
        beta=beta,
        pf=float(pf),
        method="Monte Carlo",
        var_names=var_names,
        iterations=n_samples,
        converged=bool(0 < pf < 1),
        extra={"failures": failures, "n_samples": n_samples, "cov_pf": cov_pf},
    )


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #
def _gradient(g: LimitState, x: np.ndarray, eps: float) -> np.ndarray:
    """Central-difference gradient of ``g`` at ``x``."""
    x = np.asarray(x, dtype=float)
    grad = np.zeros_like(x)
    for i in range(x.size):
        h = eps * max(1.0, abs(x[i]))
        xp = x.copy()
        xm = x.copy()
        xp[i] += h
        xm[i] -= h
        grad[i] = (float(g(*xp)) - float(g(*xm))) / (2.0 * h)
    return grad


def _equivalent_normal(variables: Sequence[Distribution], x: np.ndarray):
    """Rackwitz-Fiessler equivalent-normal mean/std for each variable at ``x``.

    Matches the CDF and PDF of the true distribution at the point ``x_i``:

        sig_eq = phi(Phi^{-1}(F_i(x_i))) / f_i(x_i)
        mu_eq  = x_i - sig_eq * Phi^{-1}(F_i(x_i))

    For a genuine normal variable this returns its own (mu, sigma) exactly.
    """
    mu_eq = np.empty(len(variables))
    sig_eq = np.empty(len(variables))
    for i, v in enumerate(variables):
        if isinstance(v, Normal):
            mu_eq[i] = v.mu
            sig_eq[i] = v.sigma
            continue
        xi = float(x[i])
        cdf = float(np.clip(v.cdf(xi), 1e-12, 1 - 1e-12))
        z = float(inv_Phi(cdf))
        pdf = float(v.pdf(xi))
        if pdf <= 0:
            # fall back to the true moments if the density underflows
            mu_eq[i] = v.mean
            sig_eq[i] = v.std
            continue
        s = float(stats.norm.pdf(z) / pdf)
        sig_eq[i] = s
        mu_eq[i] = xi - s * z
    return mu_eq, sig_eq
