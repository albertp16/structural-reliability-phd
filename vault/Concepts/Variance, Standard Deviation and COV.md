---
title: Variance, Standard Deviation and COV
tags: [concept, civ563d, distribution]
---

# Variance, Standard Deviation and COV

These three measures quantify the **dispersion** (spread) of a
[[Random Variables|random variable]] about its mean. They are the second-moment summaries
introduced in [[Expectation and Moments]] and are central to reliability, where scatter
drives the [[Reliability Index and Probability of Failure|probability of failure]].

## Variance

The **variance** is the second central moment — the mean squared deviation from the mean:

$$\sigma_X^2 = \mathrm{Var}(X) = E[(X-\mu_X)^2] = E[X^2] - \mu_X^2 .$$

The right-hand form (computational formula) is usually the easiest to evaluate. Variance has
the **squared units** of $X$. Key properties:

$$\mathrm{Var}(aX+b) = a^2\,\mathrm{Var}(X), \qquad
\mathrm{Var}(X+Y) = \sigma_X^2 + \sigma_Y^2 + 2\,\mathrm{Cov}(X,Y),$$

with the last term zero for uncorrelated variables (see [[Covariance and Correlation]]).

## Standard deviation

The **standard deviation** restores the original units:

$$\sigma_X = \sqrt{\mathrm{Var}(X)} .$$

It is the natural scale for spread and appears directly in the
[[Reliability Index and Probability of Failure|reliability index]] $\beta=\mu_M/\sigma_M$.

## Coefficient of variation (COV)

The **COV** is a dimensionless, relative measure of dispersion:

$$\delta_X = \frac{\sigma_X}{\mu_X} \quad(\text{often quoted as a percentage}).$$

Because it is unitless, the COV lets us compare variability across quantities of different
magnitude or units — e.g. steel yield strength ($\delta\approx0.08$) versus live load
($\delta\approx0.25$). It is the headline input to most code-calibration formulas.

> [!tip]
> A small COV means a tight, predictable variable; a large COV means high relative scatter
> and, all else equal, a higher $P_f$. Typical structural values: dead load $\delta\approx0.10$,
> concrete strength $\delta\approx0.15$–$0.18$.

```python
import strel
X = strel.Normal(mu=30, sigma=4.5)
print(X.var(), X.std(), X.cov())   # 20.25, 4.5, 0.15
```

## See also
- [[Expectation and Moments]]
- [[Skewness and Kurtosis]]
- [[Covariance and Correlation]]
- [[Reliability Index and Probability of Failure]]
- [[Aleatory vs Epistemic Uncertainty]]
