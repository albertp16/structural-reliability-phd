"""strel - a teaching-oriented structural reliability solver.

Built around the CIV563D course modules (De La Salle University):

* **Module 1** - descriptive statistics & uncertainty  -> :mod:`strel.descriptive`
* **Module 2** - probability of events & rules          -> :mod:`strel.probability`
* **Module 3** - analytical distributions               -> :mod:`strel.distributions`
* reliability analysis (MVFOSM / FORM / Monte Carlo)    -> :mod:`strel.reliability`

Quick start::

    import strel
    R = strel.Normal(mu=100, sigma=15)     # resistance
    S = strel.Normal(mu=50,  sigma=10)     # load
    res = strel.form(lambda r, s: r - s, [R, S], names=["R", "S"])
    print(res)                             # beta, Pf, design point, sensitivities
"""
from __future__ import annotations

from . import data
from .descriptive import (
    SampleStats,
    coefficient_of_variation,
    describe,
    frequency_table,
    kurtosis_coefficient,
    sample_mean,
    sample_std,
    sample_variance,
    sampling_error,
    skewness_coefficient,
)
from .distributions import (
    Bernoulli,
    Binomial,
    Distribution,
    Exponential,
    LogNormal,
    Normal,
    Phi,
    Poisson,
    Triangular,
    Uniform,
    inv_Phi,
    phi,
    standard_normal_table,
)
from .probability import (
    Event,
    addition_rule,
    addition_rule_three,
    bayes,
    conditional_probability,
    multiplication_rule,
    are_independent,
    total_probability,
)
from .reliability import (
    ReliabilityResult,
    form,
    monte_carlo,
    mvfosm,
    rs_reliability_index,
)

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "data",
    # descriptive (Module 1)
    "describe",
    "SampleStats",
    "sample_mean",
    "sample_variance",
    "sample_std",
    "coefficient_of_variation",
    "sampling_error",
    "skewness_coefficient",
    "kurtosis_coefficient",
    "frequency_table",
    # probability (Module 2)
    "Event",
    "addition_rule",
    "addition_rule_three",
    "conditional_probability",
    "multiplication_rule",
    "are_independent",
    "total_probability",
    "bayes",
    # distributions (Module 3)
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
    # reliability solver
    "form",
    "mvfosm",
    "monte_carlo",
    "rs_reliability_index",
    "ReliabilityResult",
]
