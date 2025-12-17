"""
Funciones de análisis estadístico para el proyecto.
"""
from __future__ import annotations

from typing import Dict, Optional, Tuple

import numpy as np
import pandas as pd


def central_tendency(series: pd.Series) -> Dict[str, object]:
    s = pd.to_numeric(series, errors="coerce").dropna()
    if s.empty:
        return {"media": np.nan, "mediana": np.nan, "moda": np.nan}
    moda = s.mode()
    return {
        "media": float(s.mean()),
        "mediana": float(s.median()),
        "moda": float(moda.iloc[0]) if not moda.empty else np.nan,
    }


def dispersion(series: pd.Series) -> Dict[str, float]:
    s = pd.to_numeric(series, errors="coerce").dropna()
    if s.empty:
        return {"varianza": np.nan, "desviacion_std": np.nan, "rango": np.nan}
    return {
        "varianza": float(s.var(ddof=1)),
        "desviacion_std": float(s.std(ddof=1)),
        "rango": float(s.max() - s.min()),
    }


def frequency_table(series: pd.Series, normalize: bool = False, dropna: bool = True) -> pd.DataFrame:
    s = series.dropna() if dropna else series
    freq = s.value_counts(normalize=normalize).rename("frecuencia" if not normalize else "proporcion")
    return freq.to_frame()


def correlation_matrix(df: pd.DataFrame, method: str = "pearson") -> pd.DataFrame:
    num = df.select_dtypes(include=["number"]).copy()
    if num.empty:
        return pd.DataFrame()
    return num.corr(method=method)
