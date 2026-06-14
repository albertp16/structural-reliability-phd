---
title: Module 1 - Roles of Probability and Statistics in Engineering
tags: [module, civ563d, m1, uncertainty]
---

# Module 1 — Roles of Probability and Statistics in Engineering

> In dealing with real‑world problems, **uncertainties are unavoidable**. The job
> of the engineer is to recognise every major source of uncertainty and reason
> about it quantitatively.

## The two kinds of uncertainty
Uncertainty splits into two broad types — the central organising idea of the course:

| | [[Aleatory vs Epistemic Uncertainty|Aleatory]] | [[Aleatory vs Epistemic Uncertainty|Epistemic]] |
|---|---|---|
| Source | natural randomness / inherent variability | imperfect models & limited knowledge |
| Reducible? | **no** (inherent in nature) | **yes** (better data / models) |
| Expressed as | a calculated probability or risk | uncertainty *in* that estimated risk |

See [[Aleatory vs Epistemic Uncertainty]].

## Characterising data
Engineering data (annual extreme wind gusts, rainfall intensity, settlements…)
show a **range** of values, some occurring more frequently than others. We
summarise them with:

- [[Histograms and Frequency Distributions]] — counts & fraction‑of‑total per interval
- [[Sample Statistics]] — the sample mean $\bar x$ and unbiased sample variance $s^2$
- [[Variance, Standard Deviation and COV]] — dispersion and the dimensionless c.o.v. $\delta = s/\bar x$
- **Sampling error** $s/\sqrt{n}$ — how well the sample pins the central value (an *epistemic* contribution)

> [!example] Datasets in this vault
> The PAGASA **annual extreme wind gusts** (51 yr) and **rainfall intensity** (29 yr)
> records are bundled in `strel.data` — see [[strel Python Reference]].

## Epistemic uncertainty — the cantilever beam
The simple‑beam deflection $\delta_B = \dfrac{PL^3}{3EI}$ assumes linear‑elastic
material, plane sections, and a rigid support. Testing real beams gives ratios of
**measured / calculated** deflection whose mean is a **model bias factor** (≈ 1.06)
and whose c.o.v. (≈ 0.079) *is* the epistemic model uncertainty.

## Design & decision‑making under uncertainty
Because both kinds of uncertainty are unavoidable, optimal design is a **cost–benefit
trade‑off** carried out in the language of **probability and risk** — not by blindly
assuming worst‑case conditions (which may be excessively costly or unsafe). This
motivates the whole reliability programme: [[Reliability Index and Probability of Failure]].

## Connects to
- Next: [[Module 2 - Fundamentals of Probability Models]]
- Code: [[strel Python Reference]] (`strel.describe`, `strel.frequency_table`)
