---
title: strel Python Reference
tags: [reference, python, code, civ563d]
---

# `strel` — Python Reference

The daily code library for this vault. `strel` is the MIT‑licensed solver shipped
in the repo; one `import` covers all three modules plus reliability analysis.

```bash
pip install -e ".[all]"      # from the repo root
```

```python
import strel
strel.__version__
```

## Module 1 — descriptive statistics
```python
from strel import data, describe, frequency_table

g = data.wind_gusts()              # PAGASA annual extreme gusts (51 yr)
s = describe(g)                    # SampleStats dataclass
s.mean, s.std, s.cov, s.sampling_error, s.skewness

ft = frequency_table(g, bins=[10,15,20,25,30,35,40,45,50,55])
list(ft.rows())                    # (low, high, count, fraction) per interval
```
→ see [[Sample Statistics]], [[Histograms and Frequency Distributions]].

## Module 2 — probability of events
```python
from strel import Event, addition_rule, conditional_probability, bayes, total_probability

S = Event({"OOO","OON","ONO","NOO","ONN","NON","NNO","NNN"})
Event({"ONN","NON","NNO"}).probability(of=S)        # 0.375

addition_rule(0.75, 0.50, 0.40)                      # P(A∪B)=0.85
conditional_probability(0.40, 0.50)                  # P(A|B)=0.80
bayes(p_a_given=[0.01,0.03,0.10], p_partition=[0.6,0.3,0.1], index=2)
```
→ see [[Addition Rule]], [[Conditional Probability]], [[Total Probability and Bayes Theorem]].

## Module 3 — distributions
Every distribution shares one interface: `.pdf/.pmf`, `.cdf`, `.ppf`,
`.mean/.std/.var/.cov`, and `.prob_less/.prob_greater/.prob_between`.

```python
import strel

X  = strel.Normal(1.2, 0.4)
X.prob_greater(1.5)                 # 0.227  (Example 3.9)
X.percentile(0.90)                  # 90th-percentile value

Xl = strel.LogNormal.from_moments(mean=1.2, std=0.4)   # same μ,σ as X
Xl.prob_greater(1.5)                # 0.198  (Example 3.12)

strel.Binomial(6, 0.6).pmf(4)       # 0.311  (Example 3.6)
strel.Poisson(4).prob_greater(1)    # 0.908  (P(X≥2), Example 3.20)
```
Constructors worth knowing: `Normal.from_cov`, `LogNormal.from_moments`,
`LogNormal.from_median_cov`, `Poisson.from_rate`, `Exponential.from_mean`.
→ see [[Normal Distribution]], [[Lognormal Distribution]], [[Binomial Distribution]], [[Poisson Distribution]].

## Reliability — the solver
```python
import strel
R = strel.LogNormal.from_moments(mean=120, std=18)   # resistance
S = strel.Normal(70, 14)                             # load
g = lambda r, s: r - s                               # g>0 safe, g<0 failure

strel.form(g, [R, S], names=["R","S"])               # β, Pf, design point, α
strel.monte_carlo(g, [R, S], n_samples=1_000_000)    # verification
```
→ see [[Reliability Solver Recipes]] and [[FORM - First Order Reliability Method]].

## Plotting (optional, needs matplotlib)
```python
from strel.plotting import plot_histogram_with_pdf, plot_distribution, plot_limit_state_2d
```

## See also
- Notebooks `notebooks/01…04` mirror these snippets with figures.
- Dashboard: `streamlit run webapp/app.py`.
