# Changelog

All notable changes to this project are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project follows
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] — 2026-06-14

Initial public release.

### Added
- **Solver package `strel`**
  - `descriptive` — sample mean/variance/std/COV, sampling error, skewness,
    kurtosis, frequency tables (Module 1).
  - `probability` — `Event` set algebra and the probability rules: addition,
    conditional, multiplication/independence, total probability, Bayes (Module 2).
  - `distributions` — `Normal`, `LogNormal`, `Uniform`, `Exponential`,
    `Triangular`, `Bernoulli`, `Binomial`, `Poisson` with a unified interface;
    standard-normal helpers `Phi`, `inv_Phi` (Module 3).
  - `reliability` — `mvfosm`, `form` (HL-RF with Rackwitz–Fiessler equivalent
    normals), `monte_carlo`, and the closed-form `rs_reliability_index`; results
    expose `beta`, `pf`, design point and sensitivity factors.
  - `data` — built-in PAGASA wind-gust and rainfall datasets.
  - Optional `plotting` helpers (matplotlib).
- **32 tests** validating against the course's worked examples.
- **4 Jupyter notebooks**, one per module plus the reliability solver (executed).
- **Obsidian vault** of 38 interlinked notes (modules, concepts, distributions,
  worked examples, Python reference).
- **Streamlit dashboard** (`webapp/app.py`) with descriptive-statistics,
  distribution-explorer and reliability-solver pages.
- Packaging (`pyproject.toml`), MIT license, contributing guide, citation file,
  and GitHub Actions CI.

[0.1.0]: https://github.com/albertp16/structural-reliability-phd/releases/tag/v0.1.0
