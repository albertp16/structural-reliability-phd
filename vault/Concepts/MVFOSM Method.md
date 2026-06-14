---
title: MVFOSM Method
tags: [concept, civ563d, reliability]
---

# MVFOSM Method

The **Mean-Value First-Order Second-Moment** (MVFOSM) method is the simplest way to estimate
the [[Reliability Index and Probability of Failure|reliability index]] $\beta$. It needs only
the **means** and **standard deviations** (first two moments) of the variables — no full
distributions.

## Linearization at the mean

Given a limit-state function $g(\mathbf{X})$ of random variables $X_1,\dots,X_n$, expand $g$
in a first-order Taylor series **about the mean point** $\boldsymbol{\mu}=(\mu_1,\dots,\mu_n)$:

$$g(\mathbf{X}) \approx g(\boldsymbol{\mu}) + \sum_{i=1}^{n}
\left.\frac{\partial g}{\partial X_i}\right|_{\boldsymbol{\mu}} (X_i - \mu_i) .$$

Taking moments of this linear approximation (and assuming uncorrelated $X_i$) gives

$$\mu_g \approx g(\boldsymbol{\mu}), \qquad
\sigma_g^2 \approx \sum_{i=1}^{n}\left(\left.\frac{\partial g}{\partial X_i}\right|_{\boldsymbol{\mu}}\right)^{2}\sigma_i^2 .$$

Hence the MVFOSM reliability index is

$$\boxed{\;\beta = \frac{g(\boldsymbol{\mu})}{\sqrt{\displaystyle\sum_{i=1}^{n}
\left(\partial g/\partial X_i\right)^2\sigma_i^2}}\;}$$

and $P_f\approx\Phi(-\beta)$. For correlated variables add the cross terms
$2\sum_{i<j}(\partial_i g)(\partial_j g)\,\mathrm{Cov}(X_i,X_j)$ — see
[[Covariance and Correlation]].

## Lack of invariance — the key weakness

> [!warning]
> MVFOSM is **not invariant** to the algebraic form of $g$. Mechanically equivalent but
> mathematically different formulations of the *same* limit state (e.g. $R-S$ vs $R/S-1$)
> give **different** values of $\beta$, because the derivatives are taken at the mean point,
> which generally does **not** lie on the failure surface $g=0$.

This invariance defect is precisely what the [[FORM - First Order Reliability Method|Hasofer–Lind
FORM]] fixes by linearizing at the **design point** on $g=0$ instead of at the mean.

> [!example]
> For the linear margin $M=R-S$, MVFOSM is *exact* and invariant:
> $\beta=(\mu_R-\mu_S)/\sqrt{\sigma_R^2+\sigma_S^2}$, matching
> [[Reliability Index and Probability of Failure]].

```python
import strel
# g = R - S, with R ~ N(120,12), S ~ N(80,10)
g = lambda R, S: R - S
res = strel.mvfosm(
    g,
    [strel.Normal(120, 12), strel.Normal(80, 10)],
    names=["R", "S"],
)
print(res.beta, res.pf)
print(res.sensitivity())     # alpha_i contributions
```

## See also
- [[Reliability Index and Probability of Failure]]
- [[FORM - First Order Reliability Method]]
- [[Monte Carlo Simulation]]
- [[Variance, Standard Deviation and COV]]
- [[Reliability Solver Recipes]]
