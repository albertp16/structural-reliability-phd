"""Generate (and optionally execute) the CIV563D learning notebooks.

Run from the repo root::

    python scripts/build_notebooks.py            # build + execute
    python scripts/build_notebooks.py --no-exec  # build only (faster)

The notebooks are committed to ``notebooks/`` so they render on GitHub.
"""
from __future__ import annotations

import sys
from pathlib import Path

import nbformat as nbf
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks"
OUT.mkdir(exist_ok=True)


def md(*lines: str):
    return new_markdown_cell("\n".join(lines))


def code(*lines: str):
    return new_code_cell("\n".join(lines))


# --------------------------------------------------------------------------- #
# Notebook 1 - Module 1: uncertainty & descriptive statistics
# --------------------------------------------------------------------------- #
def notebook_1():
    nb = new_notebook()
    nb.cells = [
        md(
            "# Module 1 - Roles of Probability & Statistics in Engineering",
            "",
            "*CIV563D - Structural Reliability (De La Salle University)*",
            "",
            "Uncertainty in engineering comes in two flavours:",
            "",
            "| Type | Source | Reducible? |",
            "|------|--------|-----------|",
            "| **Aleatory** | natural randomness / inherent variability | no |",
            "| **Epistemic** | imperfect models & limited knowledge | yes (better data/models) |",
            "",
            "We characterise *aleatory* uncertainty with the sample **mean / variance / "
            "standard deviation / c.o.v.**, and *epistemic* uncertainty with the **sampling "
            "error** of the central value.",
        ),
        code(
            "import numpy as np",
            "import matplotlib.pyplot as plt",
            "import strel",
            "from strel import data",
            "print('strel', strel.__version__)",
        ),
        md("## 1. Real data - PAGASA annual extreme wind gusts",
           "The 51-year record used in *Sample Problem No. 1*."),
        code(
            "gusts = data.wind_gusts()",
            "print('n =', gusts.size, '  range =', gusts.min(), '-', gusts.max())",
            "stats = strel.describe(gusts)",
            "print(stats)",
        ),
        md("### Frequency table & histogram",
           "Reproducing Module 1, Table 2 (counts and fraction of total observations)."),
        code(
            "edges = [10, 15, 20, 25, 30, 35, 40, 45, 50, 55]",
            "ft = strel.frequency_table(gusts, bins=edges)",
            "for lo, hi, c, frac in ft.rows():",
            "    print(f'{int(lo):3d}-{int(hi)-1:<3d}  count={c:2d}  fraction={frac:.3f}')",
        ),
        code(
            "from strel.plotting import plot_histogram_with_pdf",
            "fit = strel.Normal(stats.mean, stats.std)",
            "ax = plot_histogram_with_pdf(gusts, fit, bins=edges, label='wind gusts')",
            "ax.set_xlabel('gust speed (m/s)')",
            "ax.set_title('Annual extreme wind gusts: histogram + fitted normal pdf')",
            "plt.show()",
        ),
        md("## 2. Rainfall intensity (Module 1, Table 3)"),
        code(
            "rain = data.rainfall_intensity()",
            "print(strel.describe(rain))",
        ),
        md(
            "## 3. Epistemic uncertainty - the cantilever-beam model",
            "",
            "The simple-beam deflection $\\delta_B = \\dfrac{PL^3}{3EI}$ rests on idealised "
            "assumptions (linear-elastic, plane sections, rigid support). Testing real beams "
            "gives ratios of *measured / calculated* deflection whose **mean is a model bias "
            "factor** and whose c.o.v. is the **epistemic uncertainty**.",
        ),
        code(
            "ratios = data.deflection_ratios()",
            "s = strel.describe(ratios)",
            "print(f'bias factor (mean) = {s.mean:.3f}')",
            "print(f'epistemic c.o.v.   = {s.cov:.3f}')",
            "print(f'sampling error     = {s.sampling_error:.4f}  (epistemic, shrinks with n)')",
        ),
        md(
            "**Takeaway.** The deflection equation *underestimates* the true deflection by "
            "~6% (bias 1.06), with ~8% model uncertainty. In design we carry both the "
            "aleatory scatter of loads/strengths **and** this epistemic model error - exactly "
            "what the reliability solver in Notebook 4 propagates.",
        ),
    ]
    return nb


# --------------------------------------------------------------------------- #
# Notebook 2 - Module 2: probability of events
# --------------------------------------------------------------------------- #
def notebook_2():
    nb = new_notebook()
    nb.cells = [
        md(
            "# Module 2 - Fundamentals of Probability Models",
            "",
            "Probability is a numerical measure of the likelihood of an **event** relative to "
            "a **sample space** (possibility space). We build up the rules from set theory.",
        ),
        code("import strel", "from strel.probability import Event, posterior_distribution"),
        md(
            "## 1. Sample space & events - the bulldozer problem",
            "Three bulldozers, each *operational* (O) or *not* (N) after 6 months, each "
            "equally likely. What is $P(\\text{exactly 1 operational})$?",
        ),
        code(
            "S = Event({'OOO','OON','ONO','NOO','ONN','NON','NNO','NNN'})",
            "one_op = Event({'ONN','NON','NNO'})",
            "print('sample space size :', len(S))",
            "print('P(exactly 1 op)   :', one_op.probability(of=S), '= 3/8')",
        ),
        md("## 2. Set algebra", "Union `|`, intersection `&`, complement, disjoint test."),
        code(
            "A = Event({1,2,3,4}); B = Event({3,4,5,6}); U = Event(range(1,7))",
            "print('A | B  =', A | B)",
            "print('A & B  =', A & B)",
            "print('Ac     =', A.complement(U))",
            "print('disjoint(A,B)?', A.is_disjoint(B))",
        ),
        md(
            "## 3. Addition rule & conditional probability (Example 2.17)",
            "Two routes A->B during heavy rain. $P(E_1)=0.75$, $P(E_2)=0.50$, "
            "$P(E_1 E_2)=0.40$.",
        ),
        code(
            "p_union = strel.addition_rule(0.75, 0.50, 0.40)",
            "print('P(at least one route open) =', p_union)",
            "p_cond = strel.conditional_probability(0.40, 0.50)",
            "print('P(E1 | E2)                 =', p_cond)",
            "print('independent?               ', strel.are_independent(0.75, 0.50, 0.40))",
        ),
        md(
            "## 4. Multiplication rule - airline strikes (Example 2.16)",
            "Independent strike probabilities $P(A)=0.03,\\ P(B)=0.05,\\ P(C)=0.05$. "
            "Probability of *at least one* labour strike in 3 years:",
        ),
        code(
            "pa, pb, pc = 0.03, 0.05, 0.05",
            "p_none = strel.multiplication_rule(1-pa, 1-pb, 1-pc)",
            "print('P(at least one strike) =', round(1 - p_none, 4))",
        ),
        md(
            "## 5. Total probability & Bayes - hurricane damage",
            "A building may be hit by hurricane categories $C_1..C_5$ (or none). Given annual "
            "category probabilities and conditional damage probabilities, the **total** "
            "probability of damage and the **posterior** category-given-damage follow from "
            "the theorem of total probability and Bayes' rule.",
        ),
        code(
            "# prior P(category) and conditional P(damage | category)",
            "prior = [0.90, 0.05, 0.03, 0.012, 0.005, 0.003]   # C0..C5, sums to 1",
            "p_dmg = [0.00, 0.05, 0.10, 0.250, 0.500, 0.900]",
            "p_damage = strel.total_probability(p_dmg, prior)",
            "print('P(structural damage) =', round(p_damage, 4))",
            "post = posterior_distribution(p_dmg, prior)",
            "for i, p in enumerate(post):",
            "    print(f'  P(C{i} | damage) = {p:.3f}')",
        ),
        md(
            "**Reading the posterior:** before observing damage a severe hurricane is rare, "
            "but *given that damage occurred*, the probability it came from a high category "
            "jumps sharply - the engineering value of Bayesian updating.",
        ),
    ]
    return nb


# --------------------------------------------------------------------------- #
# Notebook 3 - Module 3: analytical distributions
# --------------------------------------------------------------------------- #
def notebook_3():
    nb = new_notebook()
    nb.cells = [
        md(
            "# Module 3 - Analytical Models of Random Phenomena",
            "",
            "A **random variable** maps events to the real line. Its law is described by a "
            "PMF (discrete) or PDF (continuous) and the CDF $F_X(x)=P(X\\le x)$. Every "
            "distribution in `strel` shares one interface: `.pdf/.pmf`, `.cdf`, `.ppf`, "
            "`.mean/.std/.var/.cov`, and `.prob_less/.prob_greater/.prob_between`.",
        ),
        code(
            "import numpy as np, matplotlib.pyplot as plt",
            "import strel",
            "from strel.plotting import plot_distribution",
        ),
        md(
            "## 1. The Normal distribution - storm drainage (Example 3.9)",
            "Drainage $X \\sim N(1.2, 0.4)$ mgd; the drain capacity is 1.5 mgd. The design "
            "**probability of flooding** is $P(X>1.5)$.",
        ),
        code(
            "X = strel.Normal(1.2, 0.4)",
            "print('P(flooding)      = P(X>1.5) =', round(X.prob_greater(1.5), 4))",
            "print('P(1.0 < X <= 1.6)         =', round(X.prob_between(1.0, 1.6), 4))",
            "print('90th-percentile drainage  =', round(X.percentile(0.90), 3), 'mgd')",
        ),
        md("### 68-95-99.7 rule"),
        code(
            "Z = strel.Normal(0, 1)",
            "for k in (1, 2, 3):",
            "    print(f'+/-{k} sigma: {Z.prob_between(-k, k)*100:5.1f}%')",
        ),
        md(
            "## 2. Lognormal - same moments, different tail (Example 3.12)",
            "If drainage is **lognormal** with the same mean/std, the flood probability "
            "changes - distribution choice matters.",
        ),
        code(
            "Xl = strel.LogNormal.from_moments(mean=1.2, std=0.4)",
            "print('lambda =', round(Xl.lam, 4), ' zeta =', round(Xl.zeta, 4))",
            "print('P(flooding) lognormal =', round(Xl.prob_greater(1.5), 4),",
            "      ' vs normal', round(X.prob_greater(1.5), 4))",
        ),
        code(
            "fig, ax = plt.subplots(figsize=(7,4))",
            "xs = np.linspace(0, 3, 400)",
            "ax.plot(xs, X.pdf(xs), label='Normal(1.2, 0.4)')",
            "ax.plot(xs, Xl.pdf(xs), label='LogNormal (same moments)')",
            "ax.axvline(1.5, color='k', ls='--', label='capacity 1.5')",
            "ax.set_xlabel('drainage (mgd)'); ax.set_ylabel('f(x)'); ax.legend(); plt.show()",
        ),
        md(
            "## 3. Binomial - projects on schedule (Example 3.6)",
            "$n=6$ projects, each on-schedule with $p=0.6$.",
        ),
        code(
            "B = strel.Binomial(6, 0.6)",
            "print('mean =', B.mean, ' var =', B.var, ' most-likely count =', B.mode)",
            "for x in range(7):",
            "    print(f'  P(X={x}) = {B.pmf(x):.3f}')",
        ),
        md("## 4. Poisson - severe rainstorms (Example 3.20)", "Average 4 storms/year."),
        code(
            "P = strel.Poisson(4)",
            "print('P(no storms)   =', round(P.pmf(0), 3))",
            "print('P(exactly 4)   =', round(P.pmf(4), 3))",
            "print('P(2 or more)   =', round(P.prob_greater(1), 3))",
        ),
        code(
            "fig, axes = plt.subplots(1, 2, figsize=(11,4))",
            "plot_distribution(B, ax=axes[0]); axes[0].set_title('Binomial(6, 0.6)')",
            "plot_distribution(P, ax=axes[1]); axes[1].set_title('Poisson(4)')",
            "plt.tight_layout(); plt.show()",
        ),
        md(
            "## 5. Moments & shape",
            "Mean (central tendency), variance/std (dispersion), c.o.v. (relative "
            "dispersion), and the **skewness coefficient** $\\theta=E[(X-\\mu)^3]/\\sigma^3$.",
        ),
        code(
            "for d in [strel.Normal(0,1), strel.LogNormal.from_moments(1.2,0.4), strel.Exponential(1)]:",
            "    print(f'{repr(d):35s}  skewness = {d.skewness:+.3f}')",
        ),
    ]
    return nb


# --------------------------------------------------------------------------- #
# Notebook 4 - the reliability solver
# --------------------------------------------------------------------------- #
def notebook_4():
    nb = new_notebook()
    nb.cells = [
        md(
            "# Reliability Analysis - the `strel` Solver",
            "",
            "We now combine Modules 1-3 into a **structural reliability** calculation. Define "
            "a *limit-state function* $g(\\mathbf{x})$ with the convention",
            "",
            "$$g(\\mathbf{x}) > 0 \\;\\Rightarrow\\; \\text{safe}, \\qquad g(\\mathbf{x}) < 0 "
            "\\;\\Rightarrow\\; \\text{failure}.$$",
            "",
            "The solver returns the **reliability index** $\\beta$ and the **probability of "
            "failure** $P_f = P(g<0) \\approx \\Phi(-\\beta)$ by three methods:",
            "",
            "- `mvfosm` - Mean Value First Order Second Moment (quick linearisation)",
            "- `form`   - First Order Reliability Method (Hasofer-Lind-Rackwitz-Fiessler)",
            "- `monte_carlo` - simulation (ground truth)",
        ),
        code("import numpy as np, matplotlib.pyplot as plt", "import strel"),
        md(
            "## 1. The canonical resistance-load problem",
            "$g = R - S$ with $R \\sim N(100,15)$ kN and $S \\sim N(50,10)$ kN. For two "
            "independent normals there is a closed form "
            "$\\beta = (\\mu_R-\\mu_S)/\\sqrt{\\sigma_R^2+\\sigma_S^2}$.",
        ),
        code(
            "R = strel.Normal(100, 15)",
            "S = strel.Normal(50, 10)",
            "g = lambda r, s: r - s",
            "",
            "beta_exact = strel.rs_reliability_index(100, 15, 50, 10)",
            "print('closed form  beta =', round(beta_exact, 4))",
            "print()",
            "print(strel.mvfosm(g, [R, S], names=['R','S']))",
            "print('-'*40)",
            "print(strel.form(g, [R, S], names=['R','S']))",
            "print('-'*40)",
            "print(strel.monte_carlo(g, [R, S], n_samples=1_000_000, seed=1))",
        ),
        md(
            "All three agree. **FORM** also returns the **design point** (most probable point "
            "of failure) and the **sensitivity factors** $\\alpha_i^2$ telling you which "
            "variable drives the risk.",
        ),
        code(
            "res = strel.form(g, [R, S], names=['R','S'])",
            "print('importance factors:', {k: round(v,3) for k,v in res.sensitivity().items()})",
        ),
        md(
            "## 2. Non-normal variables",
            "Real resistances are often **lognormal** (non-negative, right-skewed). FORM "
            "handles this via the Rackwitz-Fiessler equivalent-normal transform; we verify "
            "against Monte Carlo.",
        ),
        code(
            "R = strel.LogNormal.from_moments(mean=120, std=18)   # resistance",
            "S = strel.Normal(70, 14)                             # load",
            "g = lambda r, s: r - s",
            "fo = strel.form(g, [R, S], names=['R','S'])",
            "mc = strel.monte_carlo(g, [R, S], n_samples=1_000_000, seed=2)",
            "print(f'FORM        beta={fo.beta:.3f}  Pf={fo.pf:.3e}')",
            "print(f'Monte Carlo beta={mc.beta:.3f}  Pf={mc.pf:.3e}  (cov={mc.extra[\"cov_pf\"]:.3f})')",
        ),
        md(
            "## 3. A non-linear limit state & the design point",
            "Bending of a section: capacity $R$ vs a demand that grows with the square of a "
            "load amplitude, $g = R - 2S^2$. FORM finds the curved surface's closest point.",
        ),
        code(
            "R = strel.Normal(200, 20)",
            "S = strel.Normal(8, 1.5)",
            "g = lambda r, s: r - 2.0 * s**2",
            "res = strel.form(g, [R, S], names=['R','S'])",
            "print(res)",
        ),
        code(
            "from strel.plotting import plot_limit_state_2d",
            "ax = plot_limit_state_2d(g, R, S, result=res)",
            "ax.set_title('Limit state g = R - 2S^2  (green safe / red failure)')",
            "ax.set_xlabel('R'); ax.set_ylabel('S'); plt.show()",
        ),
        md(
            "## 4. Design-decision view",
            "Sweep the mean resistance (e.g. choosing a larger member) and watch $\\beta$ and "
            "$P_f$ respond - the cost/safety trade-off that Module 1 framed.",
        ),
        code(
            "means = np.linspace(90, 160, 15)",
            "betas = [strel.form(lambda r,s: r-s, [strel.Normal(m,15), strel.Normal(70,14)]).beta",
            "         for m in means]",
            "fig, ax = plt.subplots(figsize=(7,4))",
            "ax.plot(means, betas, 'o-')",
            "ax.axhline(3.0, color='r', ls='--', label='target beta = 3.0')",
            "ax.set_xlabel('mean resistance'); ax.set_ylabel('reliability index beta')",
            "ax.legend(); ax.grid(alpha=0.3); plt.show()",
        ),
        md(
            "---",
            "**Where to go next:** the same `g`, variables and methods power the Streamlit "
            "dashboard (`webapp/app.py`). Edit the limit state, the distributions, or the "
            "method and the numbers update live.",
        ),
    ]
    return nb


BUILDERS = {
    "01_module1_uncertainty_and_statistics.ipynb": notebook_1,
    "02_module2_probability.ipynb": notebook_2,
    "03_module3_distributions.ipynb": notebook_3,
    "04_reliability_solver.ipynb": notebook_4,
}


def main(execute: bool = True):
    try:
        from nbclient import NotebookClient
    except Exception:  # pragma: no cover
        execute = False

    for fname, builder in BUILDERS.items():
        nb = builder()
        nb.metadata["kernelspec"] = {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        }
        path = OUT / fname
        if execute:
            print(f"executing {fname} ...")
            client = NotebookClient(nb, timeout=300, kernel_name="python3",
                                    resources={"metadata": {"path": str(ROOT)}})
            try:
                client.execute()
            except Exception as exc:  # pragma: no cover
                print(f"  !! execution error in {fname}: {exc}")
        nbf.write(nb, path)
        print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main(execute="--no-exec" not in sys.argv)
