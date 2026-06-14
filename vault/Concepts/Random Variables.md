---
title: Random Variables
tags: [concept, civ563d, probability]
---

# Random Variables

A **random variable** (r.v.) is the bridge from the abstract
[[Set Theory and Events|sample space]] to numbers we can analyze. It assigns a real value to
each outcome, so that probability statements become statements about numerical ranges.

## Definition

A random variable $X$ is a **real-valued function** on the sample space,

$$X : S \rightarrow \mathbb{R}, \qquad \omega \mapsto X(\omega).$$

Events are then expressed as numerical conditions, e.g. $\{X\le x\}=\{\omega: X(\omega)\le x\}$,
whose probabilities are described by the [[PMF, PDF and CDF|distribution functions]] of $X$.
We write $X$ (capital) for the variable and $x$ (lower-case) for a particular value.

## Types

- **Discrete:** takes a countable set of values $\{x_1,x_2,\dots\}$. Probabilities are
  given by a **PMF** $p(x_i)=P(X=x_i)$.
  *Examples:* number of defective piles in a group ([[Binomial Distribution]]); number of
  severe storms per year ([[Poisson Distribution]]); a single pass/fail outcome
  ([[Bernoulli Distribution]]).
- **Continuous:** takes values over an interval. Probabilities are given by a **PDF**
  $f_X(x)$ with $P(X=x)=0$ for any single point.
  *Examples:* concrete strength ([[Normal Distribution]]); peak flood discharge
  ([[Lognormal Distribution]]); time between earthquakes ([[Exponential Distribution]]).
- **Mixed:** combines a continuous part with point masses (e.g. rainfall that is exactly
  zero on dry days but continuous when positive).

> [!note]
> Choosing a r.v. is a modelling decision. A load may be modelled as continuous; the *count*
> of exceedances is discrete. The physical mechanism guides which family in
> [[Module 3 - Analytical Models of Random Phenomena]] applies.

```python
import strel
X = strel.Normal(mu=30.0, sigma=4.0)     # continuous r.v. (e.g. strength, MPa)
N = strel.Binomial(n=10, p=0.2)          # discrete r.v. (count of defects)
print(X.prob_less(25))     # P(X <= 25)
print(N.pmf(2))            # P(N = 2)
```

A random variable is summarized by its [[Expectation and Moments|moments]] — mean, variance,
and higher moments — and by descriptive measures like
[[Variance, Standard Deviation and COV|COV]] and [[Skewness and Kurtosis|skewness]].

## See also
- [[Module 3 - Analytical Models of Random Phenomena]]
- [[PMF, PDF and CDF]]
- [[Expectation and Moments]]
- [[Set Theory and Events]]
- [[Normal Distribution]]
