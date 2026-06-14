"""Built-in datasets from the CIV563D modules.

These are the real example data sets used in the lectures, so the notebooks,
tests and dashboard can reproduce the textbook figures and frequency tables.
"""
from __future__ import annotations

import numpy as np

__all__ = ["wind_gusts", "rainfall_intensity", "deflection_ratios", "DATASETS"]


# Module 1, Table 1: annual extreme wind gusts (m/s) recorded over ~50 years
# at Science Garden Station, PAGASA. (Sample problem No. 1 also uses these.)
_WIND_GUSTS = [
    14, 12, 10, 17, 18, 24, 31, 15, 21, 19,   # 1961-1970
    21, 37, 21, 21, 19, 15, 30, 31, 13, 23,   # 1971-1980
    23, 30, 19, 17, 20, 15, 30, 20, 30, 15,   # 1981-1990
    21, 30, 26, 27, 50, 28, 28, 25, 20, 35,   # 1991-2000
    24, 21, 23, 24, 17, 35, 14, 20, 29, 15,   # 2001-2010
    25,                                       # 2011
]

# Module 1, Table 3: annual rainfall intensity (inches) over 29 years.
_RAINFALL = [
    43.30, 53.02, 63.52, 45.93, 48.26, 50.51, 49.57, 43.93, 46.77, 59.12,
    54.49, 47.38, 40.78, 45.05, 50.37, 54.91, 51.28, 39.91, 53.29, 67.59,
    58.71, 42.96, 55.77, 41.31, 58.83, 48.21, 44.67, 67.72, 43.11,
]

# Module 1, cantilever-beam example: ratios of measured-to-calculated
# deflections for 10 wood beams (epistemic / model uncertainty). The individual
# values were not legible in the source slides, so these are *reconstructed* to
# reproduce the reported sample statistics exactly: mean = 1.06, s = 0.084,
# c.o.v. = 0.079 (the 1.06 bias factor quoted in Module 1).
_DEFLECTION_RATIOS = [
    1.18, 0.94, 1.16, 0.96, 1.13, 0.99, 1.11, 1.01, 1.06, 1.06,
]


def wind_gusts() -> np.ndarray:
    """Annual extreme wind gusts (m/s), PAGASA Science Garden (Module 1)."""
    return np.array(_WIND_GUSTS, dtype=float)


def rainfall_intensity() -> np.ndarray:
    """Annual rainfall intensity (inches) over 29 years (Module 1)."""
    return np.array(_RAINFALL, dtype=float)


def deflection_ratios() -> np.ndarray:
    """Measured/calculated cantilever deflection ratios (Module 1, epistemic)."""
    return np.array(_DEFLECTION_RATIOS, dtype=float)


#: Registry used by the dashboard to populate its dataset picker.
DATASETS = {
    "Annual extreme wind gusts (m/s)": wind_gusts,
    "Annual rainfall intensity (in)": rainfall_intensity,
    "Cantilever deflection ratios": deflection_ratios,
}
