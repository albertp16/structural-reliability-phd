---
title: Reliability Index and Probability of Failure
tags: [concept, civ563d, reliability]
---

# Reliability Index and Probability of Failure

Structural reliability measures the chance that a system performs its intended function. The
two headline outputs are the **probability of failure** $P_f$ and the **reliability index**
$\beta$.

## Limit state and safety margin

A **limit-state function** $g(\mathbf{x})$ separates safe from failed states, with the
convention

$$g(\mathbf{x}) > 0 \;\text{(safe)}, \qquad g(\mathbf{x}) = 0 \;\text{(limit state)},
\qquad g(\mathbf{x}) < 0 \;\text{(failure)} .$$

For the basic resistance–load problem with resistance $R$ and load effect $S$, the
**safety margin** is

$$M = g = R - S .$$

Failure is the event $\{M<0\}$, so $P_f = P(M<0)=P(g<0)$.

## Reliability index

When $M$ is (approximately) normal with mean $\mu_M$ and standard deviation $\sigma_M$, define

$$\beta = \frac{\mu_M}{\sigma_M} .$$

$\beta$ is the number of standard deviations from the mean margin to the failure surface, and

$$\boxed{P_f \approx \Phi(-\beta), \qquad \beta = -\Phi^{-1}(P_f),}$$

with $\Phi$ the [[Standard Normal Distribution|standard normal CDF]]. Larger $\beta$ ⇒ smaller
$P_f$. With $\mu_M=\mu_R-\mu_S$ and (uncorrelated case)
$\sigma_M=\sqrt{\sigma_R^2+\sigma_S^2}$ — see [[Covariance and Correlation]].

## Target reliability table

| $\beta$ | $P_f \approx \Phi(-\beta)$ |
|--------:|---------------------------:|
| 2.0 | $2.3\times10^{-2}$ |
| 3.0 | $1.3\times10^{-3}$ |
| 3.5 | $2.3\times10^{-4}$ |
| 4.0 | $3.2\times10^{-5}$ |

Codes set a **target** $\beta$ (commonly $3.0$–$3.5$ for members at the ultimate limit state).

## Design point and sensitivity factors

The **design point** (most probable point, MPP) $\mathbf{x}^*$ is the point on the failure
surface $g=0$ of highest probability density — the most likely failure realization. The
**sensitivity (direction) factors** $\alpha_i$ are the direction cosines of $\beta$ at the
design point; $\alpha_i^2$ gives the fractional contribution of variable $i$ to the total
uncertainty, guiding where to refine data.

```python
import strel
# closed-form for the linear R-S case
res = strel.rs_reliability_index(mR=120, sR=12, mS=80, sS=10)
print(res.beta, res.pf)          # beta and P_f = Phi(-beta)
```

The computation of $\beta$ is the job of the [[MVFOSM Method]],
[[FORM - First Order Reliability Method]], and [[Monte Carlo Simulation]].

## See also
- [[MVFOSM Method]]
- [[FORM - First Order Reliability Method]]
- [[Monte Carlo Simulation]]
- [[Standard Normal Distribution]]
- [[Covariance and Correlation]]
