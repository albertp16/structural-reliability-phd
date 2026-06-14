---
title: Standard Normal Distribution
tags: [distribution, civ563d, continuous]
---

# Standard Normal Distribution

The **standard normal** is the [[Normal Distribution]] with zero mean and unit variance, $N(0,1)$. Tabulating it once lets us read probabilities for *any* normal variable after [[Normal Distribution|standardisation]].

## Density and distribution

$$\phi(z)=\frac{1}{\sqrt{2\pi}}e^{-z^2/2}, \qquad \Phi(z)=P(Z\le z)=\int_{-\infty}^{z}\phi(u)\,du.$$

- $\phi$ — the standard normal **pdf** (the unit bell).
- $\Phi$ — the standard normal **cdf**, tabulated in the Module 3 tables.

## Symmetry identity

Because $\phi$ is even, the lower tail mirrors the upper tail:

$$\Phi(-z)=1-\Phi(z).$$

So a table of $\Phi(z)$ for $z\ge 0$ suffices for the whole line.

## Spot values to memorise

| $z$ | $\Phi(z)$ | tail $1-\Phi(z)$ |
|---|---|---|
| 1 | 0.8413 | 0.1587 |
| 2 | 0.9772 | 0.0228 |
| 3 | 0.9987 | 0.0013 |

These reproduce the 68–95–99.7 rule: $2\Phi(z)-1$ gives $0.683,\,0.954,\,0.997$.

## Using it

To find $P(X\le x)$ for $X\sim N(\mu,\sigma)$: compute $z=(x-\mu)/\sigma$, look up $\Phi(z)$. To invert (find a percentile), use $\Phi^{-1}(p)$ — the basis of the [[Reliability Index and Probability of Failure|reliability index]], where $P_f=\Phi(-\beta)$.

> [!note]
> $\Phi^{-1}$ has no closed form; it is read from the table (or `inv_Phi`). The value $\Phi^{-1}(0.90)=1.2816$ recurs in percentile problems.

## In `strel`

```python
import strel

strel.Phi(1.0)            # 0.8413  — Φ(1)
strel.Phi(-1.0)           # 0.1587  — uses Φ(−z)=1−Φ(z)
strel.phi(0.0)            # 0.3989  — φ(0) = 1/√(2π)
strel.inv_Phi(0.90)       # 1.2816  — Φ⁻¹(0.90)

z, F = strel.standard_normal_table()   # the Module 3 table as (z, Φ(z)) columns
```

## See also

- [[Normal Distribution]]
- [[Reliability Index and Probability of Failure]]
- [[PMF, PDF and CDF]]
- [[strel Python Reference]]
