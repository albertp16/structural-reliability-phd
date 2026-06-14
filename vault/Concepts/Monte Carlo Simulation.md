---
title: Monte Carlo Simulation
tags: [concept, civ563d, reliability]
---

# Monte Carlo Simulation

Monte Carlo Simulation (MCS) estimates the
[[Reliability Index and Probability of Failure|probability of failure]] by **direct sampling**:
generate many random realizations of the input variables, evaluate the limit state, and count
how often failure occurs. It makes no linearity or distribution-shape assumptions, so it serves
as the **ground truth** against which [[MVFOSM Method|MVFOSM]] and
[[FORM - First Order Reliability Method|FORM]] are checked.

## Procedure

1. For each [[Random Variables|random variable]] $X_i$, draw a sample from its
   [[PMF, PDF and CDF|distribution]] (e.g. inverse transform $x_i=F_i^{-1}(u)$ with $u\sim U(0,1)$).
2. Evaluate the limit state $g(\mathbf{x})$ for each realization.
3. Count failures $N_{\text{fail}}=\#\{g<0\}$ over $N$ trials.

The failure probability estimator is the failure fraction:

$$\hat{P}_f = \frac{N_{\text{fail}}}{N} .$$

By the law of large numbers $\hat P_f \to P_f$ as $N\to\infty$, and
$\beta$ is recovered through the [[Standard Normal Distribution|standard normal]] inverse,

$$\hat\beta = -\Phi^{-1}(\hat P_f).$$

## Accuracy and cost

Each trial is a [[Bernoulli Distribution|Bernoulli]] outcome, so the estimator's
[[Variance, Standard Deviation and COV|coefficient of variation]] is

$$\delta_{\hat P_f} \approx \sqrt{\frac{1-P_f}{N\,P_f}} \approx \frac{1}{\sqrt{N\,P_f}}
\quad(P_f\ll1).$$

> [!warning]
> Rare failures are expensive. To estimate $P_f=10^{-4}$ with a $10\%$ COV needs
> $N\approx (1-P_f)/(\delta^2 P_f)\approx 10^{6}$ samples. **Variance-reduction**
> (importance sampling around the FORM design point, subset simulation) cuts this
> dramatically.

> [!tip]
> A practical workflow: get the design point and an approximate $\beta$ from
> [[FORM - First Order Reliability Method|FORM]], then **verify** with MCS (or importance
> sampling) for the final reported $P_f$.

```python
import strel
g = lambda R, S: R - S
res = strel.monte_carlo(
    g,
    [strel.Normal(120, 12), strel.Normal(80, 10)],
    n_samples=1_000_000,
    seed=42,
)
print(res.pf, res.beta)      # P_f = N_fail / N, beta = -Phi^{-1}(P_f)
```

## See also
- [[Reliability Index and Probability of Failure]]
- [[FORM - First Order Reliability Method]]
- [[MVFOSM Method]]
- [[Standard Normal Distribution]]
- [[Reliability Solver Recipes]]
