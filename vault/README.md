# Obsidian Vault

A knowledge base of **38 interlinked notes** covering the CIV563D modules
(Probability, Statistics & Structural Reliability) and the [`strel`](../src/strel)
solver. Every concept links to runnable Python.

## How to open it

1. Install [Obsidian](https://obsidian.md) (free).
2. **Open folder as vault** → choose this `vault/` directory.
3. Start at **`00 Home.md`** — the map of content — and follow the `[[wikilinks]]`.

You can also read the notes straight on GitHub (they're plain Markdown), but you
lose backlinks, the graph view, and link previews.

## Structure

| Folder | Contents |
|--------|----------|
| `00 Home.md` | Map of content — the entry point and index |
| `Modules/` | One overview per course module (M1 uncertainty, M2 probability, M3 distributions) |
| `Concepts/` | 19 theory notes — statistics, probability rules, moments, reliability methods |
| `Distributions/` | 8 notes — Normal, Lognormal, Bernoulli, Binomial, Poisson, Exponential, Uniform/Triangular |
| `Examples/` | 5 fully worked textbook examples you can reproduce in Python |
| `Reference/` | `strel Python Reference` + `Reliability Solver Recipes` — the code library |

## Conventions

- Notes use `[[Exact Note Title]]` wikilinks; every link resolves (no orphans).
- Math is LaTeX (`$...$` / `$$...$$`) — enable it in Obsidian (on by default).
- Most notes carry a short, verified `strel` code block tying theory to code.
- The graph view is colour-grouped by folder (see `.obsidian/graph.json`).

## Keeping it in sync

The vault, the [notebooks](../notebooks), and the [dashboard](../webapp) all call
the same [`strel`](../src/strel) package — there is one source of truth for the
math. If you change the API, update the `Reference/` notes to match.
