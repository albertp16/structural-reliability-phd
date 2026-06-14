---
title: Home
tags: [moc, civ563d]
---

# 🏗️ CIV563D — Structural Reliability

Map of content for the **Probability, Statistics & Structural Reliability** vault
(De La Salle University, Asst. Prof. Samantha L. N. Jarder‑Abuedo). Every concept
links to runnable code in the open‑source [`strel`](Reference/strel%20Python%20Reference.md)
solver, the [notebooks](Reference/strel%20Python%20Reference.md), and the live dashboard.

> [!tip] How to use this vault
> Start with a **Module** for the narrative, drill into a **Concept** for the
> theory + formula, open a **Distribution** for its pdf/cdf, and check an
> **Example** for a fully worked number you can reproduce in Python.

## 📘 Modules
- [[Module 1 - Roles of Probability and Statistics]] — uncertainty & descriptive statistics
- [[Module 2 - Fundamentals of Probability Models]] — events & probability rules
- [[Module 3 - Analytical Models of Random Phenomena]] — random variables & distributions

## 🧠 Core concepts
**Uncertainty & data (M1)**
- [[Aleatory vs Epistemic Uncertainty]]
- [[Sample Statistics]] · [[Histograms and Frequency Distributions]]
- [[Variance, Standard Deviation and COV]]

**Probability of events (M2)**
- [[Set Theory and Events]] · [[Probability Axioms]]
- [[Addition Rule]] · [[Conditional Probability]] · [[Multiplication Rule and Independence]]
- [[Total Probability and Bayes Theorem]]

**Random variables (M3)**
- [[Random Variables]] · [[PMF, PDF and CDF]]
- [[Expectation and Moments]] · [[Skewness and Kurtosis]]
- [[Covariance and Correlation]]

**Reliability analysis**
- [[Reliability Index and Probability of Failure]]
- [[MVFOSM Method]] · [[FORM - First Order Reliability Method]] · [[Monte Carlo Simulation]]

## 📈 Distributions
- [[Normal Distribution]] · [[Standard Normal Distribution]] · [[Lognormal Distribution]]
- [[Bernoulli Distribution]] · [[Binomial Distribution]] · [[Poisson Distribution]]
- [[Exponential Distribution]] · [[Uniform and Triangular Distributions]]

## 🔢 Worked examples
- [[Example 2.17 - Two Routes (Conditional Probability)]]
- [[Example 3.6 - Projects on Schedule (Binomial)]]
- [[Example 3.9 - Storm Drainage (Normal)]]
- [[Example 3.12 - Storm Drainage (Lognormal)]]
- [[Example 3.20 - Severe Rainstorms (Poisson)]]

## 💻 Reference (Python)
- [[strel Python Reference]] — the daily code library
- [[Reliability Solver Recipes]] — copy‑paste β / Pf calculations

---
*Vault lives in the open‑source repo `structural-reliability-phd`. The solver is
MIT‑licensed — see the repo root `README.md`.*
