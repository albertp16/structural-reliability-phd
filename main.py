#!/usr/bin/env python3
"""Entry point for the structural-reliability project.

    python3 main.py              # launch the Streamlit dashboard (default)
    python3 main.py dashboard    #   ... same thing, explicitly
    python3 main.py demo         # quick reliability demo in the terminal (no extra deps)
    python3 main.py test         # run the test suite
    python3 main.py notebooks    # (re)build & execute the Jupyter notebooks
    python3 main.py --help       # show all commands

Works straight from a fresh clone: it adds ``src/`` to the import path, so you
don't even need ``pip install`` to try the ``demo``.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"

# make `import strel` work without an editable install
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


def _hint(pkg: str, extra: str) -> str:
    return (f"\n  '{pkg}' is not installed. Install the extras with:\n"
            f"      python3 -m pip install -e \".[{extra}]\"\n")


def cmd_dashboard(_args) -> int:
    """Launch the Streamlit dashboard (webapp/app.py)."""
    try:
        import streamlit  # noqa: F401
    except ImportError:
        print(_hint("streamlit", "app"))
        return 1
    env = dict(os.environ)
    # ensure the subprocess can import strel even without an install
    env["PYTHONPATH"] = os.pathsep.join(
        filter(None, [str(SRC), env.get("PYTHONPATH", "")])
    )
    app = ROOT / "webapp" / "app.py"
    print(f"Launching dashboard:  {app}")
    print("Open http://localhost:8501  (Ctrl-C to stop)\n")
    return subprocess.call(
        [sys.executable, "-m", "streamlit", "run", str(app)], env=env
    )


def cmd_demo(_args) -> int:
    """Run a quick end-to-end reliability calculation in the terminal."""
    import strel

    print(f"strel {strel.__version__}\n" + "=" * 48)

    # Module 1 - describe a built-in dataset
    g = strel.data.wind_gusts()
    s = strel.describe(g)
    print("M1  PAGASA wind gusts (m/s):")
    print(f"     mean={s.mean:.2f}  std={s.std:.2f}  cov={s.cov:.3f}  n={s.n}\n")

    # Module 3 - a flood probability
    X = strel.Normal(1.2, 0.4)
    print("M3  drainage X~N(1.2,0.4), capacity 1.5 mgd:")
    print(f"     P(flooding) = P(X>1.5) = {X.prob_greater(1.5):.4f}\n")

    # Reliability - R - S problem, three methods
    R = strel.LogNormal.from_moments(mean=120, std=18)   # resistance (kN)
    S = strel.Normal(70, 14)                             # load (kN)
    limit_state = lambda r, s: r - s                     # g>0 safe, g<0 failure
    print("RE  resistance R (lognormal 120±18) vs load S (normal 70±14):")
    for name, res in [
        ("MVFOSM", strel.mvfosm(limit_state, [R, S], names=["R", "S"])),
        ("FORM  ", strel.form(limit_state, [R, S], names=["R", "S"])),
        ("MonteC", strel.monte_carlo(limit_state, [R, S], n_samples=500_000, seed=0)),
    ]:
        print(f"     {name}:  beta={res.beta:6.3f}   Pf={res.pf:.3e}")
    print("\nNext:  python3 main.py dashboard   |   open the notebooks/ or vault/")
    return 0


def cmd_test(_args) -> int:
    """Run the test suite with pytest."""
    try:
        import pytest  # noqa: F401
    except ImportError:
        print(_hint("pytest", "dev"))
        return 1
    return subprocess.call([sys.executable, "-m", "pytest", str(ROOT / "tests")])


def cmd_notebooks(args) -> int:
    """Build (and optionally execute) the learning notebooks."""
    script = ROOT / "scripts" / "build_notebooks.py"
    call = [sys.executable, str(script)]
    if args.no_exec:
        call.append("--no-exec")
    return subprocess.call(call)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="Structural reliability toolkit — launcher.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("dashboard", help="launch the Streamlit dashboard (default)")
    sub.add_parser("demo", help="quick terminal demo of the solver")
    sub.add_parser("test", help="run the test suite")
    nb = sub.add_parser("notebooks", help="(re)build the Jupyter notebooks")
    nb.add_argument("--no-exec", action="store_true", help="build without executing")

    args = parser.parse_args(argv)

    dispatch = {
        None: cmd_dashboard,        # bare `python3 main.py` -> dashboard
        "dashboard": cmd_dashboard,
        "demo": cmd_demo,
        "test": cmd_test,
        "notebooks": cmd_notebooks,
    }
    return dispatch[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
