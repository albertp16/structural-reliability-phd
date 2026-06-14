---
title: FORM - First Order Reliability Method
tags: [concept, civ563d, reliability]
---

# FORM - First Order Reliability Method

The **First-Order Reliability Method** (FORM), due to Hasofer and Lind, removes the
invariance defect of the [[MVFOSM Method]] by linearizing the limit state at the **design
point** rather than at the mean. It is the workhorse of modern code calibration.

## Transformation to standard-normal u-space

Each basic variable $X_i$ is mapped to a **standard normal** variable $U_i$ (zero mean, unit
variance, uncorrelated). For a normal $X_i$ this is simply

$$U_i = \frac{X_i - \mu_i}{\sigma_i},$$

and the limit state $g(\mathbf{x})=0$ becomes a surface $G(\mathbf{u})=0$ in the rotationally
symmetric $u$-space (see [[Standard Normal Distribution]]).

## Hasofer–Lind design point and $\beta$

Because probability density in $u$-space is highest at the origin and decays with distance,
the most probable failure point is the point on $G(\mathbf u)=0$ **closest to the origin**.
The **reliability index** is that minimum distance:

$$\beta = \min_{G(\mathbf u)=0}\lVert \mathbf u\rVert = \lVert \mathbf u^*\rVert,
\qquad P_f \approx \Phi(-\beta).$$

The minimizer $\mathbf u^*$ is the **design point (MPP)**, and the **direction cosines**

$$\alpha_i = -\frac{\partial G/\partial u_i}{\lVert\nabla G\rVert}\Big|_{\mathbf u^*},
\qquad \mathbf u^* = \beta\,\boldsymbol{\alpha},$$

are the [[Reliability Index and Probability of Failure|sensitivity factors]];
$\alpha_i^2$ partitions the total uncertainty among the variables.

## HL–RF iteration

The design point is found by the **Hasofer–Lind / Rackwitz–Fiessler** iteration: starting from
the mean, repeatedly (1) evaluate $G$ and $\nabla G$, (2) update
$\mathbf u^{(k+1)}$ toward the surface along the gradient, (3) recompute
$\beta=\lVert\mathbf u^*\rVert$, until convergence.

## Non-normal variables — equivalent normal

For non-normal $X_i$ (e.g. [[Lognormal Distribution|lognormal]] strength), the
**Rackwitz–Fiessler** technique fits, at each iteration's current point $x_i^*$, an
**equivalent normal** matching both CDF and PDF:

$$\sigma_i^{N} = \frac{\phi\!\big(\Phi^{-1}[F_i(x_i^*)]\big)}{f_i(x_i^*)}, \qquad
\mu_i^{N} = x_i^* - \sigma_i^{N}\,\Phi^{-1}\!\big[F_i(x_i^*)\big].$$

> [!tip]
> FORM is **invariant** (any equivalent form of $g$ gives the same $\beta$) and far cheaper
> than [[Monte Carlo Simulation]], at the cost of a linear approximation of the surface at
> $\mathbf u^*$. SORM adds curvature correction.

```python
import strel
g = lambda R, S: R - S
res = strel.form(
    g,
    [strel.LogNormal.from_moments(120, 12), strel.Normal(80, 10)],
    names=["R", "S"],
)
print(res.beta, res.pf)
print(res.design_point)      # u* / x* most probable point
print(res.sensitivity())     # direction cosines alpha_i
```

## See also
- [[MVFOSM Method]]
- [[Reliability Index and Probability of Failure]]
- [[Monte Carlo Simulation]]
- [[Standard Normal Distribution]]
- [[Reliability Solver Recipes]]
