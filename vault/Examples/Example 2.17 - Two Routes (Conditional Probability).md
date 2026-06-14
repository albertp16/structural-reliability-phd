---
title: Example 2.17 - Two Routes (Conditional Probability)
tags: [example, civ563d, probability]
---

# Example 2.17 - Two Routes (Conditional Probability)

A commuter can take two routes during a heavy rainstorm. Let $E_1$ be the event that route 1 is passable and $E_2$ that route 2 is passable. From past storms:

$$P(E_1)=0.75, \qquad P(E_2)=0.50, \qquad P(E_1E_2)=0.40.$$

Here $P(E_1E_2)=P(E_1\cap E_2)$ is the joint probability that *both* routes are passable.

## Part (a) — conditional probability

Given route 2 is passable, how likely is route 1 also passable? Apply [[Conditional Probability]]:

$$P(E_1\mid E_2)=\frac{P(E_1\cap E_2)}{P(E_2)}=\frac{0.40}{0.50}=0.80.$$

> [!note]
> Note $P(E_1\mid E_2)=0.80 > P(E_1)=0.75$: knowing route 2 is open *raises* the chance route 1 is open. The routes are **not** independent — see [[Multiplication Rule and Independence]] ($0.40\ne0.75\times0.50=0.375$).

## Part (b) — at least one route passable

The probability the commuter can get through on *some* route uses the [[Addition Rule]]:

$$P(E_1\cup E_2)=P(E_1)+P(E_2)-P(E_1\cap E_2)=0.75+0.50-0.40=0.85.$$

So there is an $85\%$ chance at least one route is open, and a $15\%$ chance *both* are blocked.

## In `strel`

```python
import strel

p_e1, p_e2, p_both = 0.75, 0.50, 0.40

# P(E1 | E2)
strel.conditional_probability(p_both, p_e2)     # 0.80

# P(E1 ∪ E2)
strel.addition_rule(p_e1, p_e2, p_both)         # 0.85

# independence check
strel.are_independent(p_e1, p_e2, p_both)       # False
```

## See also

- [[Conditional Probability]]
- [[Addition Rule]]
- [[Multiplication Rule and Independence]]
- [[Module 2 - Fundamentals of Probability Models]]
