---
title: Lognormal Distribution
tags: [distribution, civ563d, continuous]
---

# Lognormal Distribution

A positive random variable $X$ is **lognormal** when its natural log is normal:

$$\ln X \sim N(\lambda, \zeta).$$

Because $X = e^{\ln X} > 0$, the lognormal is strictly non-negative and right-skewed — ideal for [[Module 3 - Analytical Models of Random Phenomena|quantities]] that cannot go negative, such as material strengths, fatigue lives and flow rates.

## Density

$$f(x)=\frac{1}{\sqrt{2\pi}\,\zeta x}\exp\!\left[-\frac{1}{2}\left(\frac{\ln x-\lambda}{\zeta}\right)^2\right], \qquad x>0.$$

## Parameters

| Symbol | Meaning |
|---|---|
| $\lambda$ | mean of $\ln X$ |
| $\zeta$ | standard deviation of $\ln X$ |

These are **not** the natural-space mean and std. Convert from the moments $\mu_X, \sigma_X$ (with COV $\delta=\sigma_X/\mu_X$) via

$$\zeta^2=\ln\!\left(1+\delta^2\right), \qquad \lambda=\ln\mu_X-\tfrac12\zeta^2.$$

## Mean, median, variance

$$\mu_X=e^{\lambda+\zeta^2/2}, \qquad \text{median}=e^{\lambda}, \qquad \sigma_X^2=\mu_X^2\!\left(e^{\zeta^2}-1\right).$$

The **median** $e^{\lambda}$ is below the mean (right skew). For small COV, $\zeta\approx\delta$.

## Probabilities

Standardise in log-space and read $\Phi$:

$$P(a<X\le b)=\Phi\!\left(\frac{\ln b-\lambda}{\zeta}\right)-\Phi\!\left(\frac{\ln a-\lambda}{\zeta}\right).$$

## When to use it

- Non-negative, right-skewed data: concrete/steel strength, soil parameters, lifetimes.
- Products of many independent factors (multiplicative central limit theorem).
- Resistance variables in reliability — keeps $R>0$ in [[FORM - First Order Reliability Method]].

> [!note]
> Same mean and std as a normal, yet a *different tail* — so the flood/failure probability differs. Compare [[Example 3.9 - Storm Drainage (Normal)]] with [[Example 3.12 - Storm Drainage (Lognormal)]].

## In `strel`

```python
import strel

X = strel.LogNormal.from_moments(mean=1.2, std=0.4)   # from μ_X, σ_X
X.lam, X.zeta, X.median        # 0.1296, 0.3246, 1.138
X.prob_greater(1.5)            # 0.198   (Example 3.12)

strel.LogNormal.from_median_cov(median=1.138, cov=1/3)  # from median + COV
strel.LogNormal(lam=0.1296, zeta=0.3246)                # raw log-space params
```

## See also

- [[Normal Distribution]]
- [[Example 3.12 - Storm Drainage (Lognormal)]]
- [[Variance, Standard Deviation and COV]]
- [[Module 3 - Analytical Models of Random Phenomena]]
- [[strel Python Reference]]
