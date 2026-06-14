---
title: Reliability Solver Recipes
tags: [reference, python, reliability, civ563d]
---

# Reliability Solver Recipes

Copy‑paste calculations for the [[Reliability Index and Probability of Failure]].
Convention: limit state $g(\mathbf x) > 0$ **safe**, $g(\mathbf x) < 0$ **failure**;
$P_f = P(g<0) \approx \Phi(-\beta)$.

## 1. Two normals, closed form ($g = R - S$)
$$\beta = \frac{\mu_R - \mu_S}{\sqrt{\sigma_R^2 + \sigma_S^2}}$$
```python
import strel
strel.rs_reliability_index(mean_R=100, std_R=15, mean_S=50, std_S=10)  # 2.7735
```

## 2. The three methods, side by side
```python
R = strel.Normal(100, 15); S = strel.Normal(50, 10)
g = lambda r, s: r - s

strel.mvfosm(g, [R, S])                            # quick linearisation
strel.form(g, [R, S], names=["R","S"])             # HL-RF, non-normal aware
strel.monte_carlo(g, [R, S], n_samples=1_000_000)  # ground truth
```
- [[MVFOSM Method]] — fast, not invariant to how $g$ is written.
- [[FORM - First Order Reliability Method]] — the workhorse; returns the design point.
- [[Monte Carlo Simulation]] — any $g$, reports the c.o.v. of the estimate.

## 3. Non‑normal variables (lognormal resistance)
```python
R = strel.LogNormal.from_moments(mean=120, std=18)
S = strel.Normal(70, 14)
res = strel.form(lambda r, s: r - s, [R, S], names=["R","S"])
res.beta, res.pf
res.design_point          # most probable point of failure (R*, S*)
res.sensitivity()         # {'R': α_R², 'S': α_S²}  — what drives the risk
```
FORM uses the Rackwitz–Fiessler equivalent‑normal transform for non‑normal variables.

## 4. Non‑linear limit state
```python
R = strel.Normal(200, 20); S = strel.Normal(8, 1.5)
strel.form(lambda r, s: r - 2.0*s**2, [R, S])      # converges on the curved surface
```

## 5. Design sweep (cost vs safety)
```python
import numpy as np
betas = [strel.form(lambda r,s: r-s,
                    [strel.Normal(m,15), strel.Normal(70,14)]).beta
         for m in np.linspace(90,160,15)]
```
Raising the mean resistance lifts $\beta$ — the Module 1 trade‑off made numeric.

## Target reliability cheatsheet
| $\beta$ | $P_f \approx \Phi(-\beta)$ |
|---|---|
| 2.0 | $2.3\times10^{-2}$ |
| 3.0 | $1.3\times10^{-3}$ |
| 3.5 | $2.3\times10^{-4}$ |
| 4.0 | $3.2\times10^{-5}$ |
| 4.7 | $1.3\times10^{-6}$ |

## See also
- [[strel Python Reference]] · notebook `04_reliability_solver.ipynb` · dashboard *Reliability solver* page.
