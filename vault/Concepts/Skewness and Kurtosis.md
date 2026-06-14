---
title: Skewness and Kurtosis
tags: [concept, civ563d, distribution]
---

# Skewness and Kurtosis

The third and fourth central [[Expectation and Moments|moments]] describe the **shape** of a
distribution beyond its location and spread: asymmetry (skewness) and peakedness/tail weight
(kurtosis).

## Skewness

The **third central moment** measures asymmetry, made dimensionless by dividing by $\sigma^3$:

$$\theta = \gamma_1 = \frac{E[(X-\mu)^3]}{\sigma^3} .$$

Sign interpretation:

| $\theta$ | Shape | Mean vs median |
|----------|-------|----------------|
| $\theta>0$ | right (positive) skew, long right tail | mean $>$ median |
| $\theta=0$ | symmetric (e.g. [[Normal Distribution]]) | mean $=$ median |
| $\theta<0$ | left (negative) skew, long left tail | mean $<$ median |

Many engineering loads (wind, flood, rainfall) are positively skewed, which is why the
right-skewed [[Lognormal Distribution]] is so widely used.

## Kurtosis

The **fourth central moment**, normalized by $\sigma^4$, measures peakedness and tail weight:

$$\gamma_2 = \frac{E[(X-\mu)^4]}{\sigma^4} .$$

A [[Normal Distribution|normal]] variable has $\gamma_2 = 3$; the **excess kurtosis** is
$\gamma_2 - 3$. Positive excess (leptokurtic) means a sharper peak and **heavier tails** —
important in reliability because tail behaviour controls small failure probabilities.

> [!note]
> For low-probability events, the tail (governed by skewness and kurtosis) matters far more
> than the bulk of the distribution. Two variables with identical mean and
> [[Variance, Standard Deviation and COV|COV]] can give very different $P_f$ if their shapes
> differ.

```python
import strel
LN = strel.LogNormal.from_moments(mean=10.0, std=3.0)
print(LN.skewness)     # > 0, right-skewed
print(LN.kurtosis)     # > 3, heavier tail than normal

data = strel.data.rainfall_intensity()
print(strel.describe(data).skewness)   # sample skewness, typically positive
```

## See also
- [[Expectation and Moments]]
- [[Variance, Standard Deviation and COV]]
- [[Normal Distribution]]
- [[Lognormal Distribution]]
- [[Histograms and Frequency Distributions]]
