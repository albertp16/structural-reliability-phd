---
title: Uniform and Triangular Distributions
tags: [distribution, civ563d, continuous]
---

# Uniform and Triangular Distributions

Two **bounded** distributions for situations with *limited information* — when all you can defend is a range (uniform) or a range plus a most-likely value (triangular). Both are staples of [[Monte Carlo Simulation]] inputs.

## Uniform distribution

Equal density across an interval $(a,b)$:

$$f(x)=\frac{1}{b-a}, \qquad a< x\le b.$$

| Quantity | Value |
|---|---|
| Parameters | $a$ (min), $b$ (max) |
| Mean | $\dfrac{a+b}{2}$ |
| Variance | $\dfrac{(b-a)^2}{12}$ |

The cdf rises linearly, $F(x)=\dfrac{x-a}{b-a}$. Use it as a maximum-entropy choice when only the bounds are known.

## Triangular distribution

A peak at the mode $c$ with linear flanks to $a$ and $b$:

$$f(x)=\begin{cases}\dfrac{2(x-a)}{(b-a)(c-a)}, & a\le x\le c\\[6pt] \dfrac{2(b-x)}{(b-a)(b-c)}, & c< x\le b.\end{cases}$$

| Quantity | Value |
|---|---|
| Parameters | $a$ (min), $b$ (max), $c$ (mode) |
| Mean | $\dfrac{a+b+c}{3}$ |
| Variance | $\dfrac{a^2+b^2+c^2-ab-ac-bc}{18}$ |

## When to use them

- **Uniform**: only the plausible range is known; rounding error; a non-informative prior.
- **Triangular**: expert judgement giving optimistic ($a$), pessimistic ($b$) and most-likely ($c$) values — common in cost/schedule risk and early-stage [[Monte Carlo Simulation]].

> [!note]
> Both are subjective ([[Aleatory vs Epistemic Uncertainty|epistemic]]) models adopted for lack of data. Replace them with a fitted distribution once samples accumulate — see [[Histograms and Frequency Distributions]].

## In `strel`

```python
import strel

U = strel.Uniform(a=2, b=8)
U.mean, U.var               # 5.0, 3.0  = (8-2)²/12
U.prob_between(3, 5)        # (5-3)/(8-2) = 0.333

T = strel.Triangular(a=0, b=10, c=4)
T.mean                      # 4.667 = (0+10+4)/3
T.pdf(4)                    # peak density at the mode
```

## See also

- [[Normal Distribution]]
- [[Monte Carlo Simulation]]
- [[Aleatory vs Epistemic Uncertainty]]
- [[Module 3 - Analytical Models of Random Phenomena]]
