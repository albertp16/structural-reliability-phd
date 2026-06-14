---
title: Covariance and Correlation
tags: [concept, civ563d, distribution]
---

# Covariance and Correlation

When two [[Random Variables|random variables]] vary together, covariance and correlation
measure the **linear** dependence between them. They generalize the second moment of
[[Variance, Standard Deviation and COV]] to pairs and are essential when loads or resistances
are statistically linked.

## Covariance

The **covariance** of $X$ and $Y$ is

$$\mathrm{Cov}(X,Y) = E\big[(X-\mu_X)(Y-\mu_Y)\big] = E[XY] - \mu_X\mu_Y .$$

- $\mathrm{Cov}>0$: $X$ and $Y$ tend to move in the **same** direction.
- $\mathrm{Cov}<0$: they tend to move in **opposite** directions.
- $\mathrm{Cov}=0$: **uncorrelated** (no *linear* association).
- $\mathrm{Cov}(X,X)=\mathrm{Var}(X)$.

Covariance carries the units of $X\times Y$, which makes its magnitude hard to interpret.

## Correlation coefficient

Normalizing by the standard deviations gives the dimensionless **correlation coefficient**:

$$\rho_{XY} = \frac{\mathrm{Cov}(X,Y)}{\sigma_X\,\sigma_Y}, \qquad -1 \le \rho_{XY} \le 1 .$$

- $\rho=+1$: perfect positive linear relation; $\rho=-1$: perfect negative linear relation.
- $\rho=0$: no linear relation.
- $|\rho|$ near 1 means a strong straight-line association.

> [!note]
> $\rho$ measures **linear** dependence only. $X$ and $Y$ can be strongly dependent
> (e.g. $Y=X^2$) yet have $\rho=0$. Also, **independent $\Rightarrow$ uncorrelated**, but
> the converse is generally **false** (it holds for jointly [[Normal Distribution|normal]]
> variables).

## Why it matters in reliability

For the safety margin $M=R-S$ (see [[Reliability Index and Probability of Failure]]),

$$\sigma_M^2 = \sigma_R^2 + \sigma_S^2 - 2\rho_{RS}\,\sigma_R\sigma_S .$$

Positive correlation between resistance and load **increases** $\sigma_M$ and lowers the
reliability index, so correlations must not be ignored.

```python
import strel
X = strel.Normal(mu=5, sigma=1.0)
Y = strel.Normal(mu=8, sigma=2.0)
# correlations enter multi-variable solvers such as strel.form(...)
sR, sS, rho = 1.0, 2.0, 0.3
sM = (sR**2 + sS**2 - 2*rho*sR*sS) ** 0.5
print(sM)
```

## See also
- [[Variance, Standard Deviation and COV]]
- [[Expectation and Moments]]
- [[Reliability Index and Probability of Failure]]
- [[Multiplication Rule and Independence]]
- [[FORM - First Order Reliability Method]]
