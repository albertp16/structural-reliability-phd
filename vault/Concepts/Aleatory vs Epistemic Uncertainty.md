---
title: Aleatory vs Epistemic Uncertainty
tags: [concept, civ563d, uncertainty]
---

# Aleatory vs Epistemic Uncertainty

Engineering decisions are made under uncertainty. Following Ang & Tang, it is useful to
separate the total uncertainty into two distinct components, because they play different
roles and call for different treatment.

## Aleatory uncertainty (inherent randomness)

- The natural, **irreducible** variability of a physical phenomenon (loads, material
  strength, wind gusts, rainfall).
- Cannot be removed by collecting more data or building a better model — it is part of
  nature itself.
- Quantified by a probability distribution; it produces a **calculated risk**, e.g. the
  computed [[Reliability Index and Probability of Failure|probability of failure]] $P_f$.

> [!note]
> Aleatory uncertainty is what the [[PMF, PDF and CDF|distribution of a random variable]]
> describes. More observations sharpen our *estimate* of that distribution, but do not
> shrink the spread itself.

## Epistemic uncertainty (knowledge / modelling)

- Arises from **imperfect knowledge**: limited data, idealized models, measurement error,
  assumptions about the form of a distribution.
- It is **reducible** — better models and more data narrow it.
- It produces uncertainty **in** the risk: the $P_f$ we compute is itself uncertain.
- The [[Sample Statistics|sampling error]] $s/\sqrt{n}$ of an estimated mean is a typical
  epistemic quantity.

## Cantilever-beam bias-factor example

A common way to capture model error is a **bias factor** $N = \dfrac{\text{measured}}{\text{calculated}}$.
For tip deflection of a cantilever beam, measured-to-predicted ratios give roughly

$$\mu_N \approx 1.06, \qquad \delta_N = \frac{\sigma_N}{\mu_N} \approx 0.079 .$$

The mean $\neq 1$ signals a systematic bias in the prediction model (epistemic), while the
[[Variance, Standard Deviation and COV|coefficient of variation]] $\delta_N$ measures the
scatter of the model error. The corrected response is $X = N \cdot X_{\text{calc}}$.

> [!tip]
> In design codes, aleatory uncertainty is carried by load/resistance distributions, while
> epistemic uncertainty is often folded into conservative bias factors and partial safety
> factors.

```python
import strel
# Bias-factor data: measured/calculated deflection ratios
ratios = [1.05, 1.12, 0.98, 1.08, 1.03, 1.10]
stats = strel.describe(ratios)
print(stats.mean, stats.cov)        # ~1.06, ~0.079 (epistemic bias + scatter)
print(stats.sampling_error)         # epistemic error in the estimated mean
```

Both components feed the reliability analysis: aleatory through the variable distributions
in [[Random Variables]], epistemic through bias factors and the confidence we place on the
final number.

## See also
- [[Module 1 - Roles of Probability and Statistics]]
- [[Sample Statistics]]
- [[Variance, Standard Deviation and COV]]
- [[Reliability Index and Probability of Failure]]
