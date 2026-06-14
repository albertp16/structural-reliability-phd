---
title: Module 3 - Analytical Models of Random Phenomena
tags: [module, civ563d, m3, distributions]
---

# Module 3 — Analytical Models of Random Phenomena

> Having defined events and their probabilities, we now put **numbers on the real
> line**: a random variable and its probability distribution.

## Random variables and their laws
- [[Random Variables]] — discrete, continuous, mixed.
- [[PMF, PDF and CDF]] — the probability mass / density and the cumulative
  distribution $F_X(x)=P(X\le x)$.

## Describing a distribution
- [[Expectation and Moments]] — mean $\mu=E[X]$, the $n$‑th moment.
- [[Variance, Standard Deviation and COV]] — dispersion $\sigma^2$, $\sigma$, $\delta=\sigma/\mu$.
- Central tendency: **mode** (peak), **median** ($F=0.5$), **mean**.
- [[Skewness and Kurtosis]] — 3rd & 4th central moments (asymmetry & peakedness).
- [[Covariance and Correlation]] — for two or more variables.

## The useful distributions
| Distribution | Type | Typical use |
|---|---|---|
| [[Normal Distribution]] / [[Standard Normal Distribution]] | cont. | sums of many effects; the workhorse |
| [[Lognormal Distribution]] | cont. | non‑negative, right‑skewed (strengths, lifetimes) |
| [[Exponential Distribution]] | cont. | time between events / useful life |
| [[Uniform and Triangular Distributions]] | cont. | bounded, limited information |
| [[Bernoulli Distribution]] | disc. | single success/failure trial |
| [[Binomial Distribution]] | disc. | $x$ successes in $n$ trials |
| [[Poisson Distribution]] | disc. | random occurrences in time/space |

## Worked examples
- [[Example 3.9 - Storm Drainage (Normal)]] and [[Example 3.12 - Storm Drainage (Lognormal)]]
  — *same moments, different tail → different flood probability*.
- [[Example 3.6 - Projects on Schedule (Binomial)]]
- [[Example 3.20 - Severe Rainstorms (Poisson)]]

## Why this matters for reliability
Loads and resistances *are* random variables. Combining their distributions through
a limit‑state function gives the [[Reliability Index and Probability of Failure]],
computed with [[MVFOSM Method|MVFOSM]], [[FORM - First Order Reliability Method|FORM]],
or [[Monte Carlo Simulation]].

## Connects to
- Previous: [[Module 2 - Fundamentals of Probability Models]]
- Code: [[strel Python Reference]] (`strel.Normal`, `strel.LogNormal`, `strel.Poisson`, …)
