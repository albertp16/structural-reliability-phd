---
title: Multiplication Rule and Independence
tags: [concept, civ563d, probability]
---

# Multiplication Rule and Independence

The multiplication rule gives the probability of a **joint** occurrence (an intersection),
and **independence** is the special case where conditioning changes nothing. Both follow from
[[Conditional Probability]].

## Multiplication rule

Rearranging the definition of conditional probability,

$$P(A\cap B) = P(A\mid B)\,P(B) = P(B\mid A)\,P(A).$$

For a chain of events (general product rule),

$$P(A_1\cap A_2\cap\dots\cap A_n)
= P(A_1)\,P(A_2\mid A_1)\,P(A_3\mid A_1\cap A_2)\cdots .$$

## Statistical independence

Events $A$ and $B$ are **independent** when knowing one tells nothing about the other,
$P(A\mid B)=P(A)$. Equivalently,

$$\boxed{P(A\cap B) = P(A)\,P(B).}$$

For $n$ mutually independent events the joint probability is the product
$\prod_i P(A_i)$ — the basis for series-system reliability of independent components.

## Mutually exclusive $\neq$ independent

These are often confused but are opposites in a sense:

| | Mutually exclusive | Independent |
|---|---|---|
| Definition | $P(A\cap B)=0$ | $P(A\cap B)=P(A)P(B)$ |
| Knowing $B$ occurred | $A$ becomes **impossible** | $A$ **unchanged** |
| Can both hold (with $P>0$)? | No | — |

> [!note]
> If $A$ and $B$ are mutually exclusive with $P(A),P(B)>0$, they are **necessarily
> dependent**: learning $B$ occurred forces $P(A\mid B)=0\neq P(A)$.

> [!example]
> Two independent components each survive with $p=0.99$. The system (both must work) survives
> with $P = 0.99\times0.99 = 0.9801$.

```python
import strel
print(strel.multiplication_rule(0.99, 0.99))     # 0.9801 (independent)

# test independence from joint and marginals
print(strel.are_independent(pa=0.5, pb=0.4, pab=0.20))  # True (0.5*0.4)
print(strel.are_independent(pa=0.5, pb=0.4, pab=0.30))  # False
```

The multiplication rule supplies the intersection term needed by the [[Addition Rule]] and is
used repeatedly in [[Total Probability and Bayes Theorem]].

## See also
- [[Module 2 - Fundamentals of Probability Models]]
- [[Conditional Probability]]
- [[Addition Rule]]
- [[Total Probability and Bayes Theorem]]
- [[Set Theory and Events]]
