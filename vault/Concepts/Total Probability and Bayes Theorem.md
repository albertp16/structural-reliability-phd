---
title: Total Probability and Bayes Theorem
tags: [concept, civ563d, probability]
---

# Total Probability and Bayes Theorem

These two results let us compute the probability of an event through a set of conditioning
scenarios, and then **invert** the conditioning to update beliefs from evidence. They build
on [[Conditional Probability]] and [[Multiplication Rule and Independence]].

## Partition

Let $E_1,E_2,\dots,E_k$ form a **partition** of the sample space — they are
[[Set Theory and Events|mutually exclusive and collectively exhaustive]]:

$$E_i\cap E_j=\varnothing\ (i\neq j), \qquad \bigcup_{i=1}^{k} E_i = S .$$

## Theorem of total probability

For any event $A$,

$$P(A) = \sum_{i=1}^{k} P(A\mid E_i)\,P(E_i).$$

We "weight" each conditional probability by the prior probability of its scenario. Intuitively,
$A$ can happen via any one of the disjoint scenarios $E_i$.

## Bayes' theorem

Reversing the conditioning gives, for the scenario $E_k$,

$$P(E_k\mid A) = \frac{P(A\mid E_k)\,P(E_k)}{\displaystyle\sum_{i=1}^{k} P(A\mid E_i)\,P(E_i)} .$$

The denominator is just $P(A)$ from total probability. This converts a **prior** $P(E_k)$
into a **posterior** $P(E_k\mid A)$ after observing evidence $A$ — the engine of Bayesian
updating used to reduce [[Aleatory vs Epistemic Uncertainty|epistemic uncertainty]].

> [!example]
> A flaw is present in $2\%$ of welds ($P(E_1)=0.02$). A test detects flaws with
> $P(A\mid E_1)=0.95$ but has a $5\%$ false-positive rate $P(A\mid E_2)=0.05$. Given a
> positive test,
> $$P(E_1\mid A) = \frac{0.95(0.02)}{0.95(0.02)+0.05(0.98)} \approx 0.279.$$
> Even a "good" test leaves substantial doubt when the prior is low.

```python
import strel
cond  = [0.95, 0.05]     # P(A | E_i): detect | flaw, false positive
prior = [0.02, 0.98]     # P(E_i)
print(strel.total_probability(cond, prior))     # P(A) = denominator
print(strel.bayes(cond, prior, index=0))        # posterior P(E_1 | A) ~ 0.279
```

## See also
- [[Module 2 - Fundamentals of Probability Models]]
- [[Conditional Probability]]
- [[Multiplication Rule and Independence]]
- [[Set Theory and Events]]
- [[Aleatory vs Epistemic Uncertainty]]
