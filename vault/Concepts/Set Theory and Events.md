---
title: Set Theory and Events
tags: [concept, civ563d, probability]
---

# Set Theory and Events

Probability is built on set theory. The starting point of any
[[Module 2 - Fundamentals of Probability Models|probability model]] is to define what *can*
happen before assigning how *likely* each outcome is.

## Sample space and sample points

- The **sample space** $S$ is the set of all possible outcomes of an experiment.
- A **sample point** is an individual outcome $\in S$.
- $S$ may be **discrete** (countable, e.g. $\{0,1,2,\dots\}$ defective items) or
  **continuous** (an interval, e.g. wind speed $\ge 0$).

## Events

An **event** $E$ is a subset of $S$ ($E \subseteq S$); it *occurs* if the realized outcome
is a member of $E$.

| Term | Meaning |
|------|---------|
| Impossible event | $\varnothing$ (empty set), $P=0$ |
| Certain event | $S$ itself, $P=1$ |
| Complement $\bar{E}$ | all outcomes **not** in $E$ |
| Subset $A\subseteq B$ | $A$ occurring implies $B$ occurs |

## Operations

- **Union** $A\cup B$: $A$ or $B$ (or both) occurs.
- **Intersection** $A\cap B$: both $A$ and $B$ occur.
- **Complement** $\bar{A} = S\setminus A$.

De Morgan's laws: $\overline{A\cup B}=\bar A\cap\bar B$ and $\overline{A\cap B}=\bar A\cup\bar B$.

## Mutually exclusive vs collectively exhaustive

- **Mutually exclusive (disjoint):** $A\cap B=\varnothing$ — cannot occur together.
- **Collectively exhaustive:** $A_1\cup A_2\cup\dots\cup A_k = S$ — at least one must occur.
- A set that is **both** forms a **partition** of $S$, the key requirement for
  [[Total Probability and Bayes Theorem|total probability]].

> [!note]
> Disjoint events are about *outcomes* (they share none); independent events are about
> *probabilities* (see [[Multiplication Rule and Independence]]). These are different ideas.

```python
import strel
S = strel.Event({1, 2, 3, 4, 5, 6})     # rolling a die
A = strel.Event({2, 4, 6})               # even
B = strel.Event({4, 5, 6})               # > 3
print((A | B))      # union  {2,4,5,6}
print((A & B))      # intersection {4,6}
print(A.complement(S))   # {1,3,5}
```

Once events are defined, the [[Probability Axioms]] assign consistent probabilities and the
[[Addition Rule]] handles unions.

## See also
- [[Module 2 - Fundamentals of Probability Models]]
- [[Probability Axioms]]
- [[Addition Rule]]
- [[Total Probability and Bayes Theorem]]
- [[Multiplication Rule and Independence]]
