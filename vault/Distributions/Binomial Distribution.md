---
title: Binomial Distribution
tags: [distribution, civ563d, discrete]
---

# Binomial Distribution

The **binomial** distribution counts the number of successes $X$ in $n$ independent [[Bernoulli Distribution|Bernoulli]] trials, each with success probability $p$.

## Probability mass function

$$P(X=x)=\binom{n}{x}p^{x}(1-p)^{n-x}, \qquad x=0,1,\dots,n,$$

where $\binom{n}{x}=\dfrac{n!}{x!\,(n-x)!}$ counts the ways to arrange $x$ successes among $n$ trials.

## Parameters and moments

| Quantity | Value |
|---|---|
| Parameters | $n$ (trials), $p$ (success prob.) |
| Mean | $E[X]=np$ |
| Variance | $\mathrm{Var}[X]=np(1-p)$ |
| Std. dev. | $\sqrt{np(1-p)}$ |

The **mode** (most probable count) is near $np$; precisely $\lfloor (n+1)p\rfloor$.

## Required conditions

1. Fixed number of trials $n$.
2. Each trial is Bernoulli with the *same* $p$.
3. Trials are **independent** — see [[Multiplication Rule and Independence]].

Under these conditions $X=\sum X_i$ for independent Bernoulli $X_i$, which is why the mean and variance simply add.

## When to use it

- Number of defective items in a batch, projects finished on schedule, gusts exceeding a threshold in $n$ years.
- For large $n$ with small $p$ (rare events), the binomial limits to the [[Poisson Distribution]].

> [!example]
> [[Example 3.6 - Projects on Schedule (Binomial)]]: $n=6$, $p=0.6$ gives $P(X=4)=0.311$, mean $3.6$, and most-probable count $4$.

## In `strel`

```python
import strel

B = strel.Binomial(n=6, p=0.6)
B.pmf(4)               # 0.311
B.mean, B.var, B.std   # 3.6, 1.44, 1.2
B.mode                 # 4  (most probable number of successes)
B.prob_greater(3)      # P(X>3) = P(X≥4)
```

## See also

- [[Bernoulli Distribution]]
- [[Poisson Distribution]]
- [[Example 3.6 - Projects on Schedule (Binomial)]]
- [[Module 3 - Analytical Models of Random Phenomena]]
