# Notebooks

Four learning notebooks that mirror the course modules and drive the `strel`
solver. They are committed **with outputs** so they render on GitHub; to run them
yourself:

```bash
pip install -e ".[all]"
jupyter lab        # or: jupyter notebook
```

| Notebook | Covers |
|----------|--------|
| [`01_module1_uncertainty_and_statistics.ipynb`](01_module1_uncertainty_and_statistics.ipynb) | Aleatory vs epistemic uncertainty; sample statistics; histograms; the cantilever-beam model bias. |
| [`02_module2_probability.ipynb`](02_module2_probability.ipynb) | Sample spaces & events; addition / conditional / multiplication rules; total probability & Bayes. |
| [`03_module3_distributions.ipynb`](03_module3_distributions.ipynb) | Random variables; Normal, Lognormal, Binomial, Poisson; moments & skewness. |
| [`04_reliability_solver.ipynb`](04_reliability_solver.ipynb) | MVFOSM, FORM and Monte Carlo; design point, sensitivity, a non-linear limit state, a design sweep. |

## Rebuilding

The notebooks are generated and executed from a single script so they stay in
sync with the package:

```bash
python scripts/build_notebooks.py            # build + execute
python scripts/build_notebooks.py --no-exec  # build only
```
