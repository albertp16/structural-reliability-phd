"""Structural Reliability Dashboard (Streamlit).

An interactive front-end for the `strel` solver covering the three CIV563D
modules plus the reliability analysis. Run with::

    pip install -e ".[app]"
    streamlit run webapp/app.py
"""
from __future__ import annotations

import numpy as np
import plotly.graph_objects as go
import streamlit as st

import strel
from strel import data

st.set_page_config(
    page_title="Structural Reliability Dashboard",
    page_icon="🏗️",
    layout="wide",
)

# --------------------------------------------------------------------------- #
# distribution factory shared by the pages
# --------------------------------------------------------------------------- #
def make_distribution(name: str, c1, c2):
    """Render parameter widgets for ``name`` and return a strel distribution."""
    if name == "Normal":
        mu = c1.number_input("mean μ", value=100.0, key=f"{name}_mu")
        sg = c2.number_input("std σ", value=15.0, min_value=1e-6, key=f"{name}_sg")
        return strel.Normal(mu, sg)
    if name == "LogNormal":
        mu = c1.number_input("mean", value=100.0, min_value=1e-6, key=f"{name}_mu")
        sg = c2.number_input("std", value=15.0, min_value=1e-6, key=f"{name}_sg")
        return strel.LogNormal.from_moments(mu, sg)
    if name == "Uniform":
        a = c1.number_input("a", value=0.0, key=f"{name}_a")
        b = c2.number_input("b", value=10.0, key=f"{name}_b")
        return strel.Uniform(a, b)
    if name == "Exponential":
        rate = c1.number_input("rate ν", value=0.5, min_value=1e-6, key=f"{name}_rate")
        return strel.Exponential(rate)
    if name == "Triangular":
        a = c1.number_input("a", value=0.0, key=f"{name}_a")
        b = c2.number_input("b", value=10.0, key=f"{name}_b")
        c = c1.number_input("mode c", value=4.0, key=f"{name}_c")
        return strel.Triangular(a, b, c)
    if name == "Binomial":
        n = c1.number_input("n trials", value=6, min_value=1, step=1, key=f"{name}_n")
        p = c2.number_input("p", value=0.6, min_value=0.0, max_value=1.0, key=f"{name}_p")
        return strel.Binomial(int(n), p)
    if name == "Poisson":
        lam = c1.number_input("mean λ", value=4.0, min_value=0.0, key=f"{name}_lam")
        return strel.Poisson(lam)
    raise ValueError(name)


CONT = ["Normal", "LogNormal", "Uniform", "Exponential", "Triangular"]
ALL_DISTS = CONT + ["Binomial", "Poisson"]


# --------------------------------------------------------------------------- #
# Page 1 - descriptive statistics
# --------------------------------------------------------------------------- #
def page_descriptive():
    st.header("Module 1 · Descriptive Statistics & Uncertainty")
    st.caption("Characterise *aleatory* uncertainty (mean/var/std/cov) and *epistemic* "
               "uncertainty (sampling error of the mean).")

    left, right = st.columns([1, 2])
    with left:
        source = st.selectbox("Dataset", list(data.DATASETS) + ["Paste your own…"])
        if source == "Paste your own…":
            raw = st.text_area("values (comma/space/newline separated)",
                               "23 30 19 17 20 15 30 20 30 15")
            arr = np.array([float(x) for x in raw.replace(",", " ").split()]) if raw.strip() else None
        else:
            arr = data.DATASETS[source]()
        nbins = st.slider("histogram bins", 4, 25, 9)

    if arr is None or arr.size < 2:
        st.warning("Enter at least two values.")
        return

    s = strel.describe(arr)
    with right:
        m = st.columns(4)
        m[0].metric("n", s.n)
        m[1].metric("mean", f"{s.mean:.3g}")
        m[2].metric("std dev", f"{s.std:.3g}")
        m[3].metric("c.o.v.", f"{s.cov:.3g}")
        m = st.columns(4)
        m[0].metric("variance", f"{s.variance:.3g}")
        m[1].metric("sampling error", f"{s.sampling_error:.3g}")
        m[2].metric("skewness", f"{s.skewness:+.3g}")
        m[3].metric("median", f"{s.median:.3g}")

    counts, edges = np.histogram(arr, bins=nbins)
    centers = 0.5 * (edges[:-1] + edges[1:])
    width = edges[1] - edges[0]
    fig = go.Figure()
    fig.add_bar(x=centers, y=counts / arr.size / width, width=width * 0.95,
                name="data (density)", marker_color="#4C78A8")
    fit = strel.Normal(s.mean, s.std)
    xs = np.linspace(arr.min(), arr.max(), 300)
    fig.add_scatter(x=xs, y=fit.pdf(xs), name="fitted Normal", line=dict(color="crimson", width=3))
    fig.update_layout(height=420, bargap=0.05, xaxis_title="value",
                      yaxis_title="probability density",
                      legend=dict(orientation="h", y=1.05))
    st.plotly_chart(fig, width="stretch")


# --------------------------------------------------------------------------- #
# Page 2 - distribution explorer
# --------------------------------------------------------------------------- #
def page_distributions():
    st.header("Module 3 · Distribution Explorer")
    st.caption("Pick a distribution, set its parameters, and compute probabilities.")

    name = st.selectbox("Distribution", ALL_DISTS)
    c1, c2 = st.columns(2)
    dist = make_distribution(name, c1, c2)

    cols = st.columns(5)
    cols[0].metric("mean", f"{dist.mean:.4g}")
    cols[1].metric("std", f"{dist.std:.4g}")
    cols[2].metric("variance", f"{dist.var:.4g}")
    cov = dist.cov
    cols[3].metric("c.o.v.", "—" if np.isnan(cov) else f"{cov:.4g}")
    try:
        cols[4].metric("median", f"{dist.median:.4g}")
    except Exception:
        cols[4].metric("median", "—")

    st.subheader("Probability query")
    q1, q2, q3 = st.columns(3)
    lo, hi = dist.support()
    a = q1.number_input("a", value=float(round(lo + 0.25 * (hi - lo), 3)))
    b = q2.number_input("b", value=float(round(lo + 0.75 * (hi - lo), 3)))
    q3.markdown(
        f"**P(X ≤ a)** = {dist.prob_less(a):.4f}  \n"
        f"**P(X > b)** = {dist.prob_greater(b):.4f}  \n"
        f"**P(a < X ≤ b)** = {dist.prob_between(a, b):.4f}"
    )

    # plot pdf/pmf and cdf
    fig = go.Figure()
    if dist.kind == "discrete":
        ks = np.arange(int(np.floor(lo)), int(np.ceil(hi)) + 1)
        fig.add_bar(x=ks, y=dist.pmf(ks), name="PMF", marker_color="#4C78A8")
    else:
        xs = np.linspace(lo, hi, 400)
        ys = dist.pdf(xs)
        fig.add_scatter(x=xs, y=ys, name="PDF", line=dict(color="#4C78A8", width=3))
        mask = (xs >= a) & (xs <= b)
        fig.add_scatter(x=xs[mask], y=ys[mask], fill="tozeroy", name="P(a<X≤b)",
                        line=dict(width=0), fillcolor="rgba(76,120,168,0.35)")
    fig.update_layout(height=380, xaxis_title="x", yaxis_title="density / mass",
                      legend=dict(orientation="h", y=1.05))
    st.plotly_chart(fig, width="stretch")


# --------------------------------------------------------------------------- #
# Page 3 - reliability solver
# --------------------------------------------------------------------------- #
def page_reliability():
    st.header("Reliability Solver · β and P_f")
    st.caption("Limit state convention: g > 0 safe, g < 0 failure. "
               "Classic case g = R − S (resistance minus load).")

    st.markdown("#### Random variables")
    cR, cS = st.columns(2)
    with cR:
        st.markdown("**R — resistance / capacity**")
        rname = st.selectbox("R type", CONT, index=1, key="Rtype")
        R = _named_dist(rname, "R", default_mean=120.0, default_std=18.0)
    with cS:
        st.markdown("**S — load / demand**")
        sname = st.selectbox("S type", CONT, index=0, key="Stype")
        S = _named_dist(sname, "S", default_mean=70.0, default_std=14.0)

    st.markdown("#### Limit state")
    expr = st.text_input("g(R, S) =", value="R - S",
                         help="Any Python expression in R and S, e.g. 'R - S' or 'R - 2*S**2'.")

    def g(R_, S_):
        return eval(expr, {"np": np, "__builtins__": {}}, {"R": R_, "S": S_})

    methods = st.multiselect("Methods", ["FORM", "MVFOSM", "Monte Carlo"],
                             default=["FORM", "Monte Carlo"])
    n_mc = st.select_slider("Monte Carlo samples", [10_000, 100_000, 500_000, 1_000_000, 5_000_000],
                            value=1_000_000)

    if st.button("Run analysis", type="primary"):
        try:
            g(R.mean, S.mean)
        except Exception as exc:
            st.error(f"Could not evaluate g(R,S): {exc}")
            return

        results = {}
        if "MVFOSM" in methods:
            results["MVFOSM"] = strel.mvfosm(g, [R, S], names=["R", "S"])
        if "FORM" in methods:
            results["FORM"] = strel.form(g, [R, S], names=["R", "S"])
        if "Monte Carlo" in methods:
            results["Monte Carlo"] = strel.monte_carlo(g, [R, S], n_samples=int(n_mc), seed=0)

        cols = st.columns(len(results))
        for col, (mname, res) in zip(cols, results.items()):
            col.metric(f"{mname} · β", f"{res.beta:.3f}", f"Pf = {res.pf:.2e}")

        form_res = results.get("FORM")
        if form_res is not None:
            st.markdown("#### FORM design point & sensitivity")
            d1, d2 = st.columns(2)
            dp = form_res.design_point
            d1.write({"R*": round(float(dp[0]), 3), "S*": round(float(dp[1]), 3),
                      "iterations": form_res.iterations,
                      "converged": form_res.converged})
            sens = form_res.sensitivity()
            fig = go.Figure(go.Bar(x=list(sens), y=list(sens.values()),
                                   marker_color=["#4C78A8", "#E45756"]))
            fig.update_layout(height=300, yaxis_title="importance α²", title="Variable importance")
            d2.plotly_chart(fig, width="stretch")

        # failure-region scatter from a small Monte Carlo cloud
        rng = np.random.default_rng(0)
        rr, ss = R.rvs(4000, rng=rng), S.rvs(4000, rng=rng)
        gv = np.array([g(a, b) for a, b in zip(rr, ss)])
        fig = go.Figure()
        fig.add_scatter(x=rr[gv >= 0], y=ss[gv >= 0], mode="markers", name="safe",
                        marker=dict(size=4, color="rgba(76,120,168,0.5)"))
        fig.add_scatter(x=rr[gv < 0], y=ss[gv < 0], mode="markers", name="failure",
                        marker=dict(size=4, color="rgba(228,87,86,0.8)"))
        if form_res is not None:
            fig.add_scatter(x=[form_res.design_point[0]], y=[form_res.design_point[1]],
                            mode="markers", name="design point",
                            marker=dict(size=16, color="black", symbol="star"))
        fig.update_layout(height=460, xaxis_title="R", yaxis_title="S",
                          legend=dict(orientation="h", y=1.05),
                          title="Sample cloud — safe vs failure domain")
        st.plotly_chart(fig, width="stretch")


def _named_dist(name: str, tag: str, default_mean: float, default_std: float):
    c1, c2 = st.columns(2)
    if name in ("Normal", "LogNormal"):
        mu = c1.number_input("mean", value=default_mean, min_value=1e-6 if name == "LogNormal" else None,
                             key=f"{tag}_mu")
        sg = c2.number_input("std", value=default_std, min_value=1e-6, key=f"{tag}_sg")
        return strel.Normal(mu, sg) if name == "Normal" else strel.LogNormal.from_moments(mu, sg)
    if name == "Uniform":
        a = c1.number_input("a", value=default_mean - default_std, key=f"{tag}_a")
        b = c2.number_input("b", value=default_mean + default_std, key=f"{tag}_b")
        return strel.Uniform(a, b)
    if name == "Exponential":
        rate = c1.number_input("rate ν", value=1.0 / default_mean, min_value=1e-6, key=f"{tag}_rate")
        return strel.Exponential(rate)
    if name == "Triangular":
        a = c1.number_input("a", value=default_mean - default_std, key=f"{tag}_a")
        b = c2.number_input("b", value=default_mean + default_std, key=f"{tag}_b")
        c = (a + b) / 2
        return strel.Triangular(a, b, c)
    raise ValueError(name)


# --------------------------------------------------------------------------- #
# layout
# --------------------------------------------------------------------------- #
st.sidebar.title("🏗️ strel")
st.sidebar.caption("Structural Reliability Dashboard\nCIV563D · De La Salle University")
PAGE = st.sidebar.radio(
    "Page",
    ["Descriptive statistics", "Distribution explorer", "Reliability solver"],
)
st.sidebar.markdown("---")
st.sidebar.markdown(
    "Powered by the open-source [`strel`](https://github.com/albertp16/structural-reliability-phd) "
    "solver. Same code as the notebooks."
)

if PAGE == "Descriptive statistics":
    page_descriptive()
elif PAGE == "Distribution explorer":
    page_distributions()
else:
    page_reliability()
