---
title: PMF, PDF and CDF
tags: [concept, civ563d, distribution]
---

# PMF, PDF and CDF

These three functions fully describe the probability law of a
[[Random Variables|random variable]]. The PMF and PDF give the local "density" of
probability; the CDF accumulates it.

## Probability mass function (discrete)

For a discrete r.v. the **PMF** gives the probability of each value:

$$p(x_i) = P(X = x_i), \qquad p(x_i)\ge 0, \qquad \sum_i p(x_i) = 1 .$$

## Probability density function (continuous)

For a continuous r.v. the **PDF** $f_X(x)$ is not a probability but a density;
probabilities come from integrating it:

$$P(a < X \le b) = \int_a^b f_X(x)\,dx, \qquad f_X(x)\ge 0,
\qquad \int_{-\infty}^{\infty} f_X(x)\,dx = 1 .$$

For a single point $P(X=x)=0$, so $<$ and $\le$ are interchangeable for continuous variables.

## Cumulative distribution function

The **CDF** works for both types and accumulates probability up to $x$:

$$F_X(x) = P(X \le x) = \begin{cases}\displaystyle\sum_{x_i\le x} p(x_i) & \text{discrete}\\[2mm]
\displaystyle\int_{-\infty}^{x} f_X(t)\,dt & \text{continuous.}\end{cases}$$

**Properties.** $F_X$ is:
1. **non-decreasing**;
2. **right-continuous**;
3. bounded with limits $\displaystyle\lim_{x\to-\infty}F_X(x)=0$ and
   $\displaystyle\lim_{x\to+\infty}F_X(x)=1$.

Consequently $P(a<X\le b)=F_X(b)-F_X(a)$, and for continuous $X$, $f_X(x)=\dfrac{dF_X}{dx}$.
The inverse $F_X^{-1}(p)$ is the **percentile / quantile** function, used for design fractiles
and in [[Monte Carlo Simulation|inverse-transform sampling]].

```python
import strel
X = strel.Normal(mu=30, sigma=4)
print(X.pdf(30))            # density at the mean
print(X.cdf(34))            # F_X(34) = P(X <= 34)
print(X.prob_between(26, 34))   # F(34) - F(26)
print(X.percentile(0.95))   # 95th percentile = ppf(0.95)
```

The empirical analogues are the [[Histograms and Frequency Distributions|relative-frequency
and cumulative-frequency]] plots. Summaries of these functions are the
[[Expectation and Moments|moments]].

## See also
- [[Random Variables]]
- [[Expectation and Moments]]
- [[Histograms and Frequency Distributions]]
- [[Normal Distribution]]
- [[Module 3 - Analytical Models of Random Phenomena]]
