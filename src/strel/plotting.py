"""Optional matplotlib helpers for the notebooks.

Importing this module requires matplotlib (``pip install strel[plot]``). The core
solver never imports it, so the package stays lightweight for headless use.
"""
from __future__ import annotations

from typing import Optional, Sequence

import numpy as np

from .distributions import Distribution

__all__ = ["plot_histogram_with_pdf", "plot_distribution", "plot_limit_state_2d"]


def _ax(ax):
    if ax is None:
        import matplotlib.pyplot as plt

        _, ax = plt.subplots(figsize=(7, 4.5))
    return ax


def plot_histogram_with_pdf(
    data: Sequence[float],
    dist: Optional[Distribution] = None,
    bins=10,
    ax=None,
    label: str = "data",
):
    """Histogram of ``data`` (as a density) with an optional fitted ``dist`` PDF
    overlaid - the classic Module 1 "histogram and PDF" figure."""
    ax = _ax(ax)
    data = np.asarray(data, dtype=float)
    ax.hist(data, bins=bins, density=True, alpha=0.55,
            edgecolor="white", label=label)
    if dist is not None:
        lo, hi = dist.support()
        xs = np.linspace(min(lo, data.min()), max(hi, data.max()), 400)
        ax.plot(xs, dist.pdf(xs), "r-", lw=2, label=f"{type(dist).__name__} pdf")
    ax.set_ylabel("probability density")
    ax.legend()
    return ax


def plot_distribution(dist: Distribution, ax=None, show_cdf: bool = False):
    """Plot a distribution's PDF/PMF (and optionally its CDF)."""
    ax = _ax(ax)
    if dist.kind == "discrete":
        lo, hi = dist.support()
        ks = np.arange(int(np.floor(lo)), int(np.ceil(hi)) + 1)
        ax.bar(ks, dist.pmf(ks), alpha=0.7, edgecolor="white")
        ax.set_ylabel("P(X = k)")
    else:
        lo, hi = dist.support()
        xs = np.linspace(lo, hi, 400)
        ax.plot(xs, dist.pdf(xs), lw=2, label="pdf")
        if show_cdf:
            ax2 = ax.twinx()
            ax2.plot(xs, dist.cdf(xs), "g--", lw=1.5, label="cdf")
            ax2.set_ylabel("F(x)")
        ax.set_ylabel("f(x)")
    ax.set_title(repr(dist))
    ax.set_xlabel("x")
    return ax


def plot_limit_state_2d(g, var_x, var_y, result=None, ax=None, grid: int = 200):
    """Visualise a two-variable limit state: the safe/failure regions, the
    ``g = 0`` boundary, and (if given) the FORM design point."""
    ax = _ax(ax)
    xlo, xhi = var_x.support()
    ylo, yhi = var_y.support()
    xs = np.linspace(xlo, xhi, grid)
    ys = np.linspace(ylo, yhi, grid)
    X, Y = np.meshgrid(xs, ys)
    G = g(X, Y)
    ax.contourf(X, Y, G < 0, levels=[-0.5, 0.5, 1.5], colors=["#c6e7c6", "#f3c6c6"], alpha=0.6)
    ax.contour(X, Y, G, levels=[0], colors="k", linewidths=2)
    ax.plot(var_x.mean, var_y.mean, "bo", label="mean point")
    if result is not None and result.design_point is not None:
        dp = result.design_point
        ax.plot(dp[0], dp[1], "r*", ms=15, label="design point")
    ax.set_xlabel("x1")
    ax.set_ylabel("x2")
    ax.legend()
    return ax
