---
title: Example 3.9 - Storm Drainage (Normal)
tags: [example, civ563d, distribution]
---

# Example 3.9 - Storm Drainage (Normal)

The peak storm runoff $X$ at a site is modelled as $X\sim N(1.2,\,0.4)$ million gallons per day (mgd). The drainage system has a capacity of $1.5$ mgd; flooding occurs when $X>1.5$. We use the [[Normal Distribution]] and standardise through the [[Standard Normal Distribution]].

## Part (a) — probability of flooding

Standardise the capacity:

$$z=\frac{1.5-1.2}{0.4}=\frac{0.3}{0.4}=0.75.$$

$$P(\text{flood})=P(X>1.5)=1-\Phi(0.75)=1-0.7734=0.227.$$

About a **22.7%** chance of flooding on a given event.

## Part (b) — runoff in a range

$$P(1.0<X\le1.6)=\Phi\!\left(\frac{1.6-1.2}{0.4}\right)-\Phi\!\left(\frac{1.0-1.2}{0.4}\right)=\Phi(1.0)-\Phi(-0.5).$$

$$=0.8413-(1-0.6915)=0.8413-0.3085=0.533.$$

## Part (c) — 90th-percentile runoff

The design runoff exceeded only $10\%$ of the time uses $\Phi^{-1}(0.90)=1.2816$:

$$x_{0.90}=\mu+z\,\sigma=1.2+1.2816\times0.4\approx1.71\ \text{mgd}.$$

> [!note]
> Same problem, lognormal runoff: [[Example 3.12 - Storm Drainage (Lognormal)]] gives a flood probability of $0.198$ — the **distribution choice changes the answer** even with identical mean and std.

## In `strel`

```python
import strel

X = strel.Normal(mu=1.2, sigma=0.4)     # mgd
X.prob_greater(1.5)                      # 0.227   flood
X.prob_between(1.0, 1.6)                 # 0.533
X.percentile(0.90)                       # 1.713   design runoff
```

## See also

- [[Normal Distribution]]
- [[Standard Normal Distribution]]
- [[Example 3.12 - Storm Drainage (Lognormal)]]
- [[Module 3 - Analytical Models of Random Phenomena]]
