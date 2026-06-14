---
title: Module 2 - Fundamentals of Probability Models
tags: [module, civ563d, m2, probability]
---

# Module 2 — Fundamentals of Probability Models

> Probability is a **numerical measure of the likelihood** of an event relative to
> a set of alternative events. The first step in any problem is to identify the
> **possibility space** (sample space) and the **event of interest**.

## Building blocks — set theory
- [[Set Theory and Events]] — sample space $S$, sample points, events as subsets;
  union $A\cup B$, intersection $A\cap B$, complement $A^c$, disjoint sets.
- Special events: impossible $\varnothing$, certain $S$, complementary $\bar E$.
- **Mutually exclusive** (joint occurrence impossible) vs **collectively exhaustive**
  (union covers $S$). Distinct from statistical independence!

> [!example] The bulldozer sample space
> Three dozers, each O or N after 6 months → $S$ has 8 equally likely points;
> $P(\text{exactly 1 operational}) = 3/8$.

## The axioms and rules
1. [[Probability Axioms]] — $0\le P(E)\le 1$, $P(S)=1$, additivity for mutually exclusive events.
2. [[Addition Rule]] — $P(A\cup B)=P(A)+P(B)-P(A\cap B)$ (inclusion–exclusion).
3. [[Conditional Probability]] — $P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}$.
4. [[Multiplication Rule and Independence]] — $P(A\cap B)=P(A\mid B)P(B)$;
   independence ⇒ $P(A\cap B)=P(A)P(B)$.
5. [[Total Probability and Bayes Theorem]] — decompose over a partition; update beliefs with evidence.

## Worked examples
- [[Example 2.17 - Two Routes (Conditional Probability)]] — open/closed highways in heavy rain.
- Airline‑strike union via complements (Example 2.16): $P(\ge 1\text{ strike}) = 1-\prod(1-p_i)$.
- Hurricane damage via [[Total Probability and Bayes Theorem]] (Example 2.25).

## Connects to
- Previous: [[Module 1 - Roles of Probability and Statistics]]
- Next: [[Module 3 - Analytical Models of Random Phenomena]]
- Code: [[strel Python Reference]] (`strel.Event`, `strel.addition_rule`, `strel.bayes`)
