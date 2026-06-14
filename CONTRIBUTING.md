# Contributing to `strel`

Thanks for your interest! This project is both a usable reliability solver and a
teaching resource, so contributions are judged on **correctness** and **clarity**.

## Development setup

```bash
python -m pip install -e ".[all]"
pytest                 # should be all green
```

## Ground rules

1. **Every numerical claim is tested.** New distributions, rules or methods must
   come with a test that checks a known/closed-form/worked-example value. The
   existing tests in [`tests/`](tests) cross-check against the course examples —
   follow that pattern.
2. **Keep the shared interface.** New distributions subclass
   `strel.distributions.Distribution` and expose the same methods
   (`.pdf/.pmf`, `.cdf`, `.ppf`, `.mean/.std/.var/.cov`, the `prob_*` helpers) so
   the notebooks, dashboard and FORM solver keep working unchanged.
3. **The core stays light.** `strel` core depends only on `numpy` and `scipy`.
   Plotting (`matplotlib`) and the dashboard (`streamlit`, `plotly`) are optional
   extras — never import them from the core modules.
4. **Docstrings carry the math.** Reference the relevant formula (and course
   example where applicable) so a reader can connect code to theory.

## Workflow

1. Fork and branch off `main` (`feat/...`, `fix/...`, `docs/...`).
2. Make the change with tests and docstrings.
3. Run `pytest` and `ruff check .`.
4. Open a PR describing *what* and *why*; link the formula/example you validated against.

## Ideas / good first issues

- SORM (Second Order Reliability Method) on top of the FORM design point.
- Correlated variables via a Nataf transformation in `form`.
- Additional distributions (Gamma, Weibull, Gumbel/Type-I extreme value).
- Importance sampling for `monte_carlo` to reach small `Pf` efficiently.
- A system-reliability module (series/parallel bounds).

## Code style

- Python ≥ 3.9, `ruff` for linting (line length 100), type hints on public APIs.
- Prefer small, pure functions; keep randomness behind an injectable `rng`.

By contributing you agree your work is released under the project's
[MIT License](LICENSE).
