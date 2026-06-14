# strel — Structural Reliability, from scratch

[![CI](https://github.com/albertp16/structural-reliability-phd/actions/workflows/ci.yml/badge.svg)](https://github.com/albertp16/structural-reliability-phd/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](pyproject.toml)

An open-source, teaching-oriented **structural reliability solver** plus a full
learning kit — Jupyter notebooks, an Obsidian vault, and an interactive
dashboard — built around the **CIV563D** course (Probability, Statistics &
Structural Reliability, De La Salle University).

It takes you from raw engineering data all the way to a probability of failure:

```python
import strel

R = strel.LogNormal.from_moments(mean=120, std=18)   # resistance (kN)
S = strel.Normal(mu=70, sigma=14)                    # load (kN)

result = strel.form(lambda r, s: r - s, [R, S], names=["R", "S"])
print(result)
# method            : FORM (HL-RF)
# reliability index : beta = 2.317
# prob. of failure  : Pf   = 1.025e-02
# design point      : R=93.04, S=93.04
# sensitivity alpha : R=-0.704, S=+0.710
```

## What's inside

| Part | Path | What it is |
|------|------|-----------|
| 🧮 **Solver** | [`src/strel/`](src/strel) | The MIT-licensed Python package (the thing to open-source) |
| 📓 **Notebooks** | [`notebooks/`](notebooks) | 4 executed learning notebooks, one per module + the solver |
| 🗂️ **Obsidian vault** | [`vault/`](vault) | 38 interlinked notes — theory, distributions, worked examples |
| 📊 **Dashboard** | [`webapp/`](webapp) | A Streamlit app: stats, distribution explorer, reliability solver |
| ✅ **Tests** | [`tests/`](tests) | 32 tests validating against the textbook's worked numbers |

## The solver (`strel`)

A single import covers all three course modules and the reliability analysis:

- **Module 1 — descriptive statistics** (`strel.describe`, `frequency_table`):
  sample mean/variance/std/COV, sampling error, skewness, built-in PAGASA datasets.
- **Module 2 — probability of events** (`strel.Event`, `addition_rule`,
  `conditional_probability`, `total_probability`, `bayes`): set algebra and the
  probability rules.
- **Module 3 — distributions** (`Normal`, `LogNormal`, `Bernoulli`, `Binomial`,
  `Poisson`, `Exponential`, `Uniform`, `Triangular`): one shared interface —
  `.pdf/.pmf`, `.cdf`, `.ppf`, `.mean/.std/.var/.cov`,
  `.prob_less/.prob_greater/.prob_between`.
- **Reliability** (`mvfosm`, `form`, `monte_carlo`):
  - `mvfosm` — Mean Value First Order Second Moment (quick estimate)
  - `form` — First Order Reliability Method (Hasofer–Lind + Rackwitz–Fiessler;
    handles non-linear limit states and non-normal variables; returns the design
    point and sensitivity factors)
  - `monte_carlo` — simulation ground truth with the estimate's c.o.v.

Every distribution and method is checked against a worked example from the course
notes (e.g. the *storm drainage* flood probability `0.227`, the *binomial projects*
`P(X=4)=0.311`, the *Poisson rainstorms* `P(X≥2)=0.908`).

## Install

```bash
git clone https://github.com/albertp16/structural-reliability-phd.git
cd structural-reliability-phd

python -m pip install -e ".[all]"     # solver + plotting + dashboard + tests
# or a lean install of just the solver:
python -m pip install -e .
```

Extras: `.[plot]` (matplotlib), `.[app]` (Streamlit + Plotly), `.[dev]` (pytest, ruff).

## Run the pieces

One launcher drives everything — `main.py`:

```bash
python3 main.py              # launch the Streamlit dashboard (default)
python3 main.py demo         # quick reliability demo in the terminal (no extra deps)
python3 main.py test         # run the test suite
python3 main.py notebooks    # (re)build & execute the Jupyter notebooks
python3 main.py --help       # all commands
```

`main.py demo` works straight from a fresh clone (it puts `src/` on the path), so
you can try the solver before installing anything. The equivalent direct commands:

```bash
streamlit run webapp/app.py            # dashboard
pytest                                 # tests
python scripts/build_notebooks.py      # notebooks
```

Open the **Obsidian vault** by pointing Obsidian at the [`vault/`](vault) folder;
start from `00 Home.md`. Notebooks render directly on GitHub.

## Quick tour by task

| You want to… | Use |
|---|---|
| Summarise a data set | `strel.describe(data)` → [Notebook 1](notebooks/01_module1_uncertainty_and_statistics.ipynb) |
| Apply Bayes' theorem | `strel.bayes(...)` → [Notebook 2](notebooks/02_module2_probability.ipynb) |
| Compute a flood probability | `strel.Normal(1.2, 0.4).prob_greater(1.5)` → [Notebook 3](notebooks/03_module3_distributions.ipynb) |
| Find β and Pf | `strel.form(g, vars)` → [Notebook 4](notebooks/04_reliability_solver.ipynb) |

## Documentation map

The [Obsidian vault](vault) is the conceptual reference; the two pages most worth
bookmarking are [`strel Python Reference`](vault/Reference/strel%20Python%20Reference.md)
and [`Reliability Solver Recipes`](vault/Reference/Reliability%20Solver%20Recipes.md).

## Contributing & license

Contributions welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). Released under the
[MIT License](LICENSE). If you use `strel` in research, please cite it — see
[CITATION.cff](CITATION.cff).

> **Course attribution.** The examples and datasets derive from the CIV563D
> lecture modules by Asst. Prof. Samantha Louise N. Jarder-Abuedo (DLSU). The
> code, tests and docs in this repository are original and independently licensed.
