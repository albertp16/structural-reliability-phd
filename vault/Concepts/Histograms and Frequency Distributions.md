---
title: Histograms and Frequency Distributions
tags: [concept, civ563d, statistics]
---

# Histograms and Frequency Distributions

A **histogram** is the graphical summary of a sample: it shows how observations distribute
across the range of a [[Random Variables|random variable]]. It is the empirical companion to
the theoretical [[PMF, PDF and CDF|PDF/PMF]] and guides the choice of an
[[Module 3 - Analytical Models of Random Phenomena|analytical model]].

## Construction

1. Choose $k$ non-overlapping **intervals** (bins) spanning the data range, usually of equal
   width $\Delta$.
2. Count the **frequency** $n_j$ = number of observations falling in bin $j$.
3. The **relative frequency** is the fraction of total observations,

$$f_j = \frac{n_j}{n}, \qquad \sum_{j=1}^{k} f_j = 1 .$$

A bar chart of $n_j$ (or $f_j$) versus the bins is the histogram. Bin count is often taken
near $k \approx 1+3.3\log_{10} n$ (Sturges) or $k\approx\sqrt{n}$.

## Frequency (density) histogram

To compare directly with a PDF $f_X(x)$, plot the **density** so that total area equals one:

$$\text{density}_j = \frac{f_j}{\Delta} = \frac{n_j}{n\,\Delta}, \qquad
\sum_{j=1}^{k}\text{density}_j\,\Delta = 1 .$$

The **cumulative frequency** $\sum_{i\le j} f_i$ is the empirical analogue of the
[[PMF, PDF and CDF|CDF]] $F_X(x)$.

> [!tip]
> If the density histogram is bell-shaped and roughly symmetric, a [[Normal Distribution]]
> is a candidate; right-skewed positive data (wind, rainfall) often suggest a
> [[Lognormal Distribution]].

```python
import strel
data = strel.data.wind_gusts()          # PAGASA annual-max wind gusts
table = strel.frequency_table(data, bins=8)
print(table)   # interval, count, relative frequency, density, cumulative
```

The shape of the histogram reflects [[Skewness and Kurtosis|skewness and kurtosis]], and its
spread is summarized by the [[Sample Statistics|sample statistics]]. Histograms are the first
step in the workflow of [[Module 1 - Roles of Probability and Statistics]]: describe the
data, then fit a model.

## See also
- [[Module 1 - Roles of Probability and Statistics]]
- [[Sample Statistics]]
- [[PMF, PDF and CDF]]
- [[Normal Distribution]]
- [[Lognormal Distribution]]
