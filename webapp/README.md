# Dashboard

An interactive [Streamlit](https://streamlit.io) front-end for the `strel` solver.

```bash
pip install -e ".[app]"      # from the repo root
streamlit run webapp/app.py
```

Then open <http://localhost:8501>.

## Pages

- **Descriptive statistics** — load a built-in dataset (PAGASA wind gusts, rainfall)
  or paste your own; see mean/std/COV/sampling-error and a histogram with a fitted
  normal pdf. *(Module 1)*
- **Distribution explorer** — pick any distribution, set its parameters, read off
  the moments, and compute `P(X≤a)`, `P(X>b)`, `P(a<X≤b)` with a shaded pdf/pmf.
  *(Module 3)*
- **Reliability solver** — define `R`, `S` and a limit state `g(R, S)`; run MVFOSM,
  FORM and Monte Carlo; inspect β, Pf, the design point, the sensitivity factors,
  and a safe/failure sample cloud.

Everything is computed by the same [`strel`](../src/strel) package used in the
notebooks and tests — no duplicated math.

> The limit-state box on the reliability page evaluates a Python expression in
> `R` and `S` (e.g. `R - S`, `R - 2*S**2`). It runs locally on your own machine;
> do not expose this app publicly without sandboxing that input.
