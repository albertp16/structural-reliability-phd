---
title: Example 3.20 - Severe Rainstorms (Poisson)
tags: [example, civ563d, distribution]
---

# Example 3.20 - Severe Rainstorms (Poisson)

Severe rainstorms strike a region at an average rate of $\nu=4$ per year, occurring randomly and independently. Let $X$ be the number of severe storms in a one-year period; over $t=1$ yr the mean is $\lambda=\nu t=4$, so $X\sim\text{Poisson}(4)$ — see [[Poisson Distribution]].

## Part (a) — no storms in a year

$$P(X=0)=\frac{4^{0}}{0!}e^{-4}=e^{-4}=0.0183.$$

Only about a $1.8\%$ chance of a storm-free year.

## Part (b) — exactly four storms

$$P(X=4)=\frac{4^{4}}{4!}e^{-4}=\frac{256}{24}\,e^{-4}=10.667\times0.0183=0.195.$$

The count equal to the mean is the most likely, at about $19.5\%$.

## Part (c) — two or more storms

Use the complement with $P(X=1)=\dfrac{4^{1}}{1!}e^{-4}=4e^{-4}=0.0733$:

$$P(X\ge2)=1-P(0)-P(1)=1-0.0183-0.0733=0.908.$$

So a $90.8\%$ chance the region sees at least two severe storms in a year.

> [!note]
> For the Poisson, mean $=$ variance $=\lambda=4$. Over a different window $t$ just rescale: $\lambda=\nu t$ (e.g. $\lambda=2$ for a half-year).

## In `strel`

```python
import strel

P = strel.Poisson(lam=4)          # ν·t = 4·1
P.pmf(0)                           # 0.0183
P.pmf(4)                           # 0.195
P.prob_greater(1)                  # P(X≥2) = 0.908
P.mean, P.var                      # 4.0, 4.0

strel.Poisson.from_rate(rate=4, t=1)   # same model from ν and t
```

## See also

- [[Poisson Distribution]]
- [[Exponential Distribution]]
- [[Binomial Distribution]]
- [[Module 3 - Analytical Models of Random Phenomena]]
