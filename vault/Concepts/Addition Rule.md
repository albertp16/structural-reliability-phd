---
title: Addition Rule
tags: [concept, civ563d, probability]
---

# Addition Rule

The addition rule computes the probability of a **union** of [[Set Theory and Events|events]]
— the probability that *at least one* of them occurs. It follows directly from the
[[Probability Axioms]].

## Two events

$$P(A\cup B) = P(A) + P(B) - P(A\cap B).$$

The intersection term corrects for the double counting of the overlap $A\cap B$. If the
events are **mutually exclusive** ($A\cap B=\varnothing$), the overlap vanishes and this
reduces to the additivity axiom,

$$P(A\cup B) = P(A) + P(B).$$

## Three events (inclusion–exclusion)

$$
P(A\cup B\cup C) = P(A)+P(B)+P(C)
- P(A\cap B) - P(A\cap C) - P(B\cap C)
+ P(A\cap B\cap C).
$$

The pattern generalizes: add singles, subtract pairs, add triples, and so on.

> [!example]
> A structure fails if any of two limit states is exceeded. With $P(A)=0.03$, $P(B)=0.02$
> and $P(A\cap B)=0.005$,
> $$P(A\cup B) = 0.03 + 0.02 - 0.005 = 0.045.$$
> Treating them as mutually exclusive would overestimate slightly: $0.05$.

> [!tip]
> For "at least one" of *many* events it is usually easier to use the complement,
> $P(\text{at least one}) = 1 - P(\text{none})$ — especially when the events are
> [[Multiplication Rule and Independence|independent]].

```python
import strel
pa, pb, pab = 0.03, 0.02, 0.005
print(strel.addition_rule(pa, pb, pab))        # 0.045

# three-event inclusion-exclusion
print(strel.addition_rule_three(
    pa=0.03, pb=0.02, pc=0.01,
    pab=0.005, pac=0.002, pbc=0.001, pabc=0.0005))
```

The intersection term $P(A\cap B)$ links to the [[Multiplication Rule and Independence]],
which provides it from [[Conditional Probability]] when not given directly.

## See also
- [[Module 2 - Fundamentals of Probability Models]]
- [[Probability Axioms]]
- [[Set Theory and Events]]
- [[Multiplication Rule and Independence]]
- [[Conditional Probability]]
