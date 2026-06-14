---
title: Conditional Probability
tags: [concept, civ563d, probability]
---

# Conditional Probability

Conditional probability quantifies how the likelihood of an [[Set Theory and Events|event]]
$A$ changes once we **know** that another event $B$ has occurred. It is the foundation of
updating, of the [[Multiplication Rule and Independence|multiplication rule]], and of
[[Total Probability and Bayes Theorem|Bayes' theorem]].

## Definition

For $P(B)>0$,

$$P(A\mid B) = \frac{P(A\cap B)}{P(B)} .$$

## Reconstituted sample space

Knowing $B$ occurred shrinks the [[Set Theory and Events|sample space]] from $S$ to $B$:
$B$ becomes the new "universe." We then ask what fraction of that reduced space also lies in
$A$ — hence the ratio $P(A\cap B)/P(B)$. The division by $P(B)$ renormalizes so that
$P(B\mid B)=1$, consistent with the [[Probability Axioms]].

> [!note]
> Conditional probabilities are genuine probabilities: $P(\cdot\mid B)$ satisfies all three
> axioms on the reduced space $B$.

> [!example]
> A die is rolled; let $A=\{\text{outcome is }2\}$ and $B=\{\text{outcome even}\}$. Then
> $$P(A\mid B) = \frac{P(\{2\})}{P(\{2,4,6\})} = \frac{1/6}{3/6} = \frac{1}{3}.$$
> Information that the result is even raises the chance of a 2 from $1/6$ to $1/3$.

A worked engineering case — choosing between two travel routes given a known event — is
developed in [[Example 2.17 - Two Routes (Conditional Probability)]].

```python
import strel
pab = 1/6      # P(A and B)
pb  = 3/6      # P(B)
print(strel.conditional_probability(pab, pb))   # 0.3333...
```

Rearranging the definition gives the [[Multiplication Rule and Independence|multiplication rule]]
$P(A\cap B)=P(A\mid B)P(B)$, and combining several conditionals over a partition yields
[[Total Probability and Bayes Theorem|total probability and Bayes' theorem]].

## See also
- [[Module 2 - Fundamentals of Probability Models]]
- [[Multiplication Rule and Independence]]
- [[Total Probability and Bayes Theorem]]
- [[Example 2.17 - Two Routes (Conditional Probability)]]
- [[Probability Axioms]]
