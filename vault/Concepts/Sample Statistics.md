---
title: Sample Statistics
tags: [concept, civ563d, statistics]
---

# Sample Statistics

Sample statistics summarize a finite set of observations $x_1,\dots,x_n$ and serve as
**estimates** of the underlying population (model) parameters of a [[Random Variables|random variable]].
Because they are computed from a finite sample, they carry [[Aleatory vs Epistemic Uncertainty|epistemic]]
uncertainty.

## Central tendency

The **sample mean** estimates the population mean $\mu$:

$$\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i .$$

The **median** is the middle value (50th percentile); the **mode** is the most frequent
value. For a symmetric distribution all three coincide; their separation is an early hint
of [[Skewness and Kurtosis|skewness]].

## Dispersion

The **unbiased sample variance** uses the divisor $n-1$ (Bessel's correction) so that
$E[s^2]=\sigma^2$:

$$s^2 = \frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar{x})^2 .$$

The **sample standard deviation** is $s=\sqrt{s^2}$, and the dimensionless sample
**coefficient of variation** (see [[Variance, Standard Deviation and COV]]) is

$$\hat{\delta} = \frac{s}{\bar{x}} .$$

## Sampling error (epistemic)

The sample mean is itself a random quantity. Its standard deviation, the **standard error**,

$$\mathrm{SE}(\bar{x}) = \frac{s}{\sqrt{n}},$$

measures how precisely $\bar{x}$ estimates $\mu$. It shrinks as $n$ grows — this is the
**reducible** part of uncertainty. By contrast, $s$ estimates the *irreducible* aleatory
spread and does **not** vanish with more data.

> [!example]
> If $s=12$ and $n=36$, then $\mathrm{SE}(\bar{x}) = 12/6 = 2$. Quadrupling the sample to
> $n=144$ halves the error to $1$.

```python
import strel
data = strel.data.wind_gusts()       # PAGASA wind-gust dataset
stats = strel.describe(data)
print(stats.mean, stats.std, stats.cov)
print(stats.median, stats.skewness)
print(stats.sampling_error)          # s / sqrt(n)
```

These estimates feed directly into [[Histograms and Frequency Distributions|histograms]] and
into fitting [[Module 3 - Analytical Models of Random Phenomena|analytical distributions]]
such as the [[Normal Distribution]] or [[Lognormal Distribution]].

## See also
- [[Module 1 - Roles of Probability and Statistics]]
- [[Histograms and Frequency Distributions]]
- [[Variance, Standard Deviation and COV]]
- [[Aleatory vs Epistemic Uncertainty]]
- [[Expectation and Moments]]
