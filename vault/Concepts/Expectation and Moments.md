---
title: Expectation and Moments
tags: [concept, civ563d, distribution]
---

# Expectation and Moments

The **expectation** operator collapses a [[PMF, PDF and CDF|distribution]] into single-number
summaries called **moments**. These are the theoretical counterparts of the
[[Sample Statistics|sample statistics]].

## Expected value (mean)

For a [[Random Variables|random variable]] $X$ the mean is the probability-weighted average:

$$\mu_X = E[X] = \begin{cases}\displaystyle\sum_i x_i\,p(x_i) & \text{discrete}\\[2mm]
\displaystyle\int_{-\infty}^{\infty} x\,f_X(x)\,dx & \text{continuous.}\end{cases}$$

Expectation is **linear**: $E[aX+b]=a\,E[X]+b$ and $E[X+Y]=E[X]+E[Y]$.
For a function, $E[g(X)] = \sum g(x_i)p(x_i)$ or $\int g(x)f_X(x)\,dx$ (law of the unconscious
statistician).

## Moments

The **$n$-th moment about the origin** and **about the mean (central)** are

$$E[X^n], \qquad \mu_n = E[(X-\mu_X)^n].$$

| Moment | Quantity | Captures |
|--------|----------|----------|
| 1st (origin) | $\mu_X = E[X]$ | location |
| 2nd (central) | $\sigma^2 = E[(X-\mu)^2]$ | spread → [[Variance, Standard Deviation and COV]] |
| 3rd (central) | $E[(X-\mu)^3]$ | asymmetry → [[Skewness and Kurtosis]] |
| 4th (central) | $E[(X-\mu)^4]$ | peakedness/tails → [[Skewness and Kurtosis]] |

The first moment **is** the mean; higher central moments describe shape.

## Other central-tendency measures

- **Median** $x_{0.5}$: $F_X(x_{0.5})=0.5$.
- **Mode**: value(s) maximizing $f_X(x)$ or $p(x_i)$.

For a symmetric distribution mean = median = mode; their separation diagnoses
[[Skewness and Kurtosis|skewness]].

> [!example]
> A fair die: $E[X]=\frac{1}{6}(1+2+\dots+6)=3.5$, the mean number of pips, even though $3.5$
> is never observed.

```python
import strel
X = strel.Normal(mu=30, sigma=4)
print(X.mean(), X.var())          # first moment, second central moment
N = strel.Binomial(n=10, p=0.2)
print(N.mean())                    # n*p = 2.0
```

## See also
- [[Random Variables]]
- [[PMF, PDF and CDF]]
- [[Variance, Standard Deviation and COV]]
- [[Skewness and Kurtosis]]
- [[Sample Statistics]]
