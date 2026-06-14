---
title: Normal Distribution
tags: [distribution, civ563d, continuous]
---

# Normal Distribution

The **normal** (Gaussian) distribution is the workhorse of [[Module 3 - Analytical Models of Random Phenomena]]. By the central limit theorem, the sum of many small independent effects tends to be normal — which is why it models so many measured quantities in civil engineering.

## Definition

A random variable $X \sim N(\mu, \sigma)$ has probability density

$$f(x)=\frac{1}{\sigma\sqrt{2\pi}}\exp\!\left[-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2\right], \qquad -\infty < x < \infty.$$

The curve is the familiar symmetric bell, centred on $\mu$ and with spread set by $\sigma$.

## Parameters and moments

| Quantity | Symbol | Value |
|---|---|---|
| Location (mean) | $\mu$ | $E[X]=\mu$ |
| Scale (std. dev.) | $\sigma$ | $\mathrm{Var}[X]=\sigma^2$ |
| COV | $\delta$ | $\sigma/\mu$ |

The parameters *are* the [[Expectation and Moments|mean]] and the [[Variance, Standard Deviation and COV|standard deviation]] — no conversion needed. Skewness is $0$ and excess kurtosis is $0$ (see [[Skewness and Kurtosis]]).

## The 68–95–99.7 rule

For any normal variable the probability mass within a few standard deviations of the mean is fixed:

- $P(\mu-\sigma < X \le \mu+\sigma) \approx 0.683$
- $P(\mu-2\sigma < X \le \mu+2\sigma) \approx 0.954$
- $P(\mu-3\sigma < X \le \mu+3\sigma) \approx 0.997$

## Standardisation

Probabilities are evaluated by mapping to the [[Standard Normal Distribution]] through

$$z=\frac{x-\mu}{\sigma}, \qquad P(X\le x)=\Phi\!\left(\frac{x-\mu}{\sigma}\right).$$

This reduces *every* normal problem to one table lookup of $\Phi$.

> [!note]
> Because the normal extends to $-\infty$, it can assign small probabilities to negative values. For non-negative quantities (strengths, lifetimes) prefer the [[Lognormal Distribution]].

## When to use it

- Sums/averages of many independent contributions.
- Measurement errors, material moduli, loads of additive origin.
- The reference distribution in the [[MVFOSM Method]] and the transformed space of [[FORM - First Order Reliability Method]].

## In `strel`

```python
import strel

X = strel.Normal(mu=1.2, sigma=0.4)      # N(1.2, 0.4)
X.mean, X.std, X.cov                      # 1.2, 0.4, 0.333
X.prob_greater(1.5)                       # P(X>1.5) = 0.227   (Example 3.9)
X.prob_between(1.0, 1.6)                  # 0.533
X.percentile(0.90)                        # 90th percentile ≈ 1.713

strel.Normal.from_cov(mean=1.2, cov=1/3)  # build from a COV instead of σ
```

## See also

- [[Standard Normal Distribution]]
- [[Lognormal Distribution]]
- [[Example 3.9 - Storm Drainage (Normal)]]
- [[Module 3 - Analytical Models of Random Phenomena]]
- [[strel Python Reference]]
