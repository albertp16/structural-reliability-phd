---
title: Probability Axioms
tags: [concept, civ563d, probability]
---

# Probability Axioms

Probability is a set function $P(\cdot)$ that assigns a real number to every
[[Set Theory and Events|event]] in a sample space $S$, subject to three axioms
(Kolmogorov). All of probability theory follows from them.

## The three axioms

**Axiom 1 — Non-negativity / bounding.** For every event $E\subseteq S$,
$$0 \le P(E) \le 1 .$$

**Axiom 2 — Normalization.** The certain event has probability one,
$$P(S) = 1 .$$

**Axiom 3 — Additivity.** For **mutually exclusive** events $A\cap B=\varnothing$,
$$P(A\cup B) = P(A) + P(B),$$
and more generally for a countable disjoint collection,
$$P\!\left(\bigcup_i A_i\right) = \sum_i P(A_i) .$$

## Useful corollaries

From the axioms one derives:

- **Complement rule:** $P(\bar E) = 1 - P(E)$, since $E\cup\bar E=S$ and they are disjoint.
- **Impossible event:** $P(\varnothing) = 0$.
- **Monotonicity:** if $A\subseteq B$ then $P(A)\le P(B)$.
- **General addition** (events not disjoint), see [[Addition Rule]]:
  $$P(A\cup B)=P(A)+P(B)-P(A\cap B).$$

> [!tip]
> The complement rule is the workhorse of reliability: it is almost always easier to compute
> "at least one failure" as $1 - P(\text{no failure})$. The same logic gives
> $P_f = 1 - P_{\text{safe}}$ in [[Reliability Index and Probability of Failure]].

> [!example]
> If a component survives a load with $P=0.998$, the failure probability is simply
> $P_f = 1 - 0.998 = 0.002$ by the complement rule.

```python
import strel
S = strel.Event({1, 2, 3, 4, 5, 6})
E = strel.Event({1, 2})
p = E.probability(of=S)          # 2/6 satisfies Axiom 1: 0 <= p <= 1
print(p, 1 - p)                  # P(E) and P(E-bar)
```

These axioms underpin every rule in [[Module 2 - Fundamentals of Probability Models]], from
the [[Addition Rule]] to [[Conditional Probability]] and
[[Total Probability and Bayes Theorem]].

## See also
- [[Module 2 - Fundamentals of Probability Models]]
- [[Set Theory and Events]]
- [[Addition Rule]]
- [[Conditional Probability]]
