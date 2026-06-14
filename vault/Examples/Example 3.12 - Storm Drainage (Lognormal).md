---
title: Example 3.12 - Storm Drainage (Lognormal)
tags: [example, civ563d, distribution]
---

# Example 3.12 - Storm Drainage (Lognormal)

Reconsider the drainage site of [[Example 3.9 - Storm Drainage (Normal)]], but model the peak runoff $X$ as **lognormal** with the *same* mean $\mu_X=1.2$ mgd and standard deviation $\sigma_X=0.4$ mgd. Capacity is still $1.5$ mgd. See [[Lognormal Distribution]].

## Step 1 — log-space parameters

With COV $\delta=\sigma_X/\mu_X=0.4/1.2=0.3333$:

$$\zeta^{2}=\ln\!\left(1+\delta^{2}\right)=\ln\!\left(1+0.1111\right)=0.1054, \qquad \zeta=0.3246.$$

$$\lambda=\ln\mu_X-\tfrac12\zeta^{2}=\ln 1.2-0.0527=0.1823-0.0527=0.1296.$$

The median is $e^{\lambda}=e^{0.1296}=1.138$ mgd — *below* the mean, reflecting right skew.

## Step 2 — probability of flooding

$$P(\text{flood})=P(X>1.5)=1-\Phi\!\left(\frac{\ln 1.5-\lambda}{\zeta}\right).$$

$$\frac{\ln 1.5-0.1296}{0.3246}=\frac{0.4055-0.1296}{0.3246}=\frac{0.2759}{0.3246}=0.850.$$

$$P(\text{flood})=1-\Phi(0.850)=1-0.8023=0.198.$$

## Comparison

| Model | Same $\mu,\sigma$ | $P(X>1.5)$ |
|---|---|---|
| Normal ([[Example 3.9 - Storm Drainage (Normal)]]) | yes | $0.227$ |
| Lognormal (this note) | yes | $0.198$ |

> [!note]
> Identical first two moments, yet the lognormal's lighter upper tail predicts a **lower** flood probability ($0.198$ vs $0.227$). **The choice of distribution matters** — fit the shape, not just the mean and variance.

## In `strel`

```python
import strel

X = strel.LogNormal.from_moments(mean=1.2, std=0.4)
X.lam, X.zeta, X.median     # 0.1296, 0.3246, 1.138
X.prob_greater(1.5)         # 0.198   flood

strel.Normal(1.2, 0.4).prob_greater(1.5)   # 0.227  for contrast
```

## See also

- [[Lognormal Distribution]]
- [[Example 3.9 - Storm Drainage (Normal)]]
- [[Variance, Standard Deviation and COV]]
- [[Module 3 - Analytical Models of Random Phenomena]]
