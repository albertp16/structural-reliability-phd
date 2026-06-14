---
title: Bernoulli Distribution
tags: [distribution, civ563d, discrete]
---

# Bernoulli Distribution

The **Bernoulli** distribution describes a *single* trial with two outcomes — "success" ($1$) with probability $p$ and "failure" ($0$) with probability $1-p$. It is the atom from which the [[Binomial Distribution]] is built.

## Probability mass function

$$p(x)=\begin{cases}p, & x=1\\[2pt] 1-p, & x=0\end{cases} \qquad\Longleftrightarrow\qquad p(x)=p^{x}(1-p)^{1-x},\; x\in\{0,1\}.$$

## Parameter and moments

| Quantity | Value |
|---|---|
| Parameter | $p\in[0,1]$ |
| Mean | $E[X]=p$ |
| Variance | $\mathrm{Var}[X]=p(1-p)$ |

Variance is maximised at $p=0.5$ (the most "uncertain" coin) and vanishes at $p=0$ or $1$ (a certain outcome). See [[Variance, Standard Deviation and COV]].

## Building block for the binomial

If $X_1,\dots,X_n$ are independent Bernoulli$(p)$ trials, their sum

$$Y=\sum_{i=1}^{n}X_i \sim \text{Binomial}(n,p)$$

counts the successes. This is exactly the link in [[Multiplication Rule and Independence|independence]] that makes the [[Binomial Distribution]] tractable.

## When to use it

- A single pass/fail, occur/not-occur, defective/sound check.
- Indicator of an event $E$: $X=\mathbf{1}_E$ has mean $P(E)$ — handy in [[Total Probability and Bayes Theorem|total-probability]] arguments.

## In `strel`

```python
import strel

X = strel.Bernoulli(p=0.6)
X.pmf(1), X.pmf(0)     # 0.6, 0.4
X.mean, X.var          # 0.6, 0.24
X.cdf(0)               # P(X≤0) = 0.4
```

## See also

- [[Binomial Distribution]]
- [[Random Variables]]
- [[PMF, PDF and CDF]]
- [[Module 3 - Analytical Models of Random Phenomena]]
