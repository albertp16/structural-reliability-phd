---
title: Example 3.6 - Projects on Schedule (Binomial)
tags: [example, civ563d, distribution]
---

# Example 3.6 - Projects on Schedule (Binomial)

A contractor handles $n=6$ projects. Each finishes on schedule independently with probability $p=0.6$. Let $X$ be the number completed on schedule. Then $X\sim\text{Binomial}(6,0.6)$ — see [[Binomial Distribution]].

## Part (a) — exactly four on schedule

$$P(X=4)=\binom{6}{4}p^{4}(1-p)^{2}=15\,(0.6)^{4}(0.4)^{2}.$$

Compute: $(0.6)^4=0.1296$, $(0.4)^2=0.16$, so

$$P(X=4)=15\times0.1296\times0.16=0.311.$$

## Part (b) — mean, variance, spread

$$\mu=np=6\times0.6=3.6, \qquad \sigma^2=np(1-p)=6\times0.6\times0.4=1.44,$$

$$\sigma=\sqrt{1.44}=1.2.$$

So on average $3.6$ of the six finish on time, with a standard deviation of about one project.

## Part (c) — most probable number

The **mode** (most probable count) is $\lfloor (n+1)p\rfloor=\lfloor 4.2\rfloor=4$. Four on-schedule projects is the single most likely outcome — consistent with part (a) being the tallest bar.

## In `strel`

```python
import strel

B = strel.Binomial(n=6, p=0.6)
B.pmf(4)               # 0.311
B.mean                 # 3.6
B.var, B.std           # 1.44, 1.2
B.mode                 # 4   (most probable number on schedule)
```

## See also

- [[Binomial Distribution]]
- [[Bernoulli Distribution]]
- [[Expectation and Moments]]
- [[Module 3 - Analytical Models of Random Phenomena]]
