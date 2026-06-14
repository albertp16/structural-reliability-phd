---
title: Exponential Distribution
tags: [distribution, civ563d, continuous]
---

# Exponential Distribution

The **exponential** distribution models the *waiting time* until the next random event — the gap between consecutive occurrences of a [[Poisson Distribution|Poisson process]], or the useful life of a component with a constant hazard rate.

## Density and distribution

$$f(t)=\nu\,e^{-\nu t}, \qquad F(t)=1-e^{-\nu t}, \qquad t\ge 0,$$

where $\nu>0$ is the **rate** (occurrences per unit time).

## Parameter and moments

| Quantity | Value |
|---|---|
| Parameter | rate $\nu$ |
| Mean | $E[T]=1/\nu$ |
| Variance | $\mathrm{Var}[T]=1/\nu^2$ |
| COV | $1$ (always) |

The COV is exactly $1$, a useful sanity check.

## Memoryless property

The exponential is the only continuous distribution that "forgets" elapsed time:

$$P(T>s+t\mid T>s)=P(T>t).$$

A used component is statistically as-good-as-new — the model implies a *constant* failure rate (the flat middle of the bathtub curve).

## Link to the Poisson

If events follow Poisson$(\nu)$, the times between events are exponential$(\nu)$, and vice versa. Counting and waiting are two views of the same process; see [[Poisson Distribution]].

## When to use it

- Time between earthquakes, storms, equipment failures.
- "Useful life" period where failures are random (not wear-out).
- Inputs to [[Monte Carlo Simulation]] of arrival/failure processes.

> [!note]
> The memoryless assumption is strong: it cannot represent wear-out (increasing hazard). For lifetimes with ageing, prefer the [[Lognormal Distribution]] or a Weibull.

## In `strel`

```python
import strel

T = strel.Exponential(rate=0.5)    # ν = 0.5 per unit time
T.mean, T.std, T.cov               # 2.0, 2.0, 1.0
T.prob_greater(3)                  # P(T>3) = e^{-1.5} = 0.223
T.prob_less(2)                     # P(T≤2) = 1 - e^{-1} = 0.632

strel.Exponential.from_mean(2.0)   # mean life 2 → rate 0.5
```

## See also

- [[Poisson Distribution]]
- [[Lognormal Distribution]]
- [[Monte Carlo Simulation]]
- [[Module 3 - Analytical Models of Random Phenomena]]
