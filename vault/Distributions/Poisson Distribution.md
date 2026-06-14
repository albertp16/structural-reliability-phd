---
title: Poisson Distribution
tags: [distribution, civ563d, discrete]
---

# Poisson Distribution

The **Poisson** distribution models the number of random occurrences $X$ in a fixed interval of time or space — earthquakes, severe storms, traffic arrivals, flaws per length of weld.

## Probability mass function

$$P(X=x)=\frac{(\nu t)^{x}}{x!}\,e^{-\nu t}, \qquad x=0,1,2,\dots$$

Write $\lambda=\nu t$ for the **mean number of occurrences** over the interval, where $\nu$ is the mean rate and $t$ the interval length.

## Parameter and moments

| Quantity | Value |
|---|---|
| Parameter | $\lambda=\nu t$ |
| Mean | $E[X]=\lambda$ |
| Variance | $\mathrm{Var}[X]=\lambda$ |

A signature feature: **mean equals variance**. If a count has variance noticeably above its mean it is over-dispersed and Poisson may be inappropriate.

## Assumptions (the Poisson process)

1. **Independent increments** — occurrences in disjoint intervals are independent.
2. **Stationarity** — the expected count is proportional to interval size, $E[X]\propto t$.
3. **No simultaneous events** — the chance of two occurrences in a vanishing interval is negligible.

## Binomial → Poisson limit

As $n\to\infty$, $p\to0$ with $np\to\lambda$ fixed, the [[Binomial Distribution]] tends to Poisson$(\lambda)$. So the Poisson is the law of *rare* events over many opportunities.

## Companion: time between events

The waiting time between consecutive Poisson occurrences is [[Exponential Distribution|exponential]] with rate $\nu$ — mean $1/\nu$.

> [!example]
> [[Example 3.20 - Severe Rainstorms (Poisson)]]: mean $4$ storms/yr gives $P(0)=e^{-4}=0.018$ and $P(X\ge2)=0.908$.

## In `strel`

```python
import strel

P = strel.Poisson(lam=4)           # λ = ν·t = 4
P.pmf(0)                            # 0.0183  = e^{-4}
P.pmf(4)                            # 0.195
P.prob_greater(1)                   # P(X≥2) = 0.908
P.mean, P.var                       # 4.0, 4.0   (equal!)

strel.Poisson.from_rate(rate=2, t=2)   # ν=2/yr over t=2 yr → λ=4
```

## See also

- [[Binomial Distribution]]
- [[Exponential Distribution]]
- [[Example 3.20 - Severe Rainstorms (Poisson)]]
- [[Module 3 - Analytical Models of Random Phenomena]]
