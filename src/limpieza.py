"""
Funciones de limpieza para el proyecto de medicamentos vencidos.

NOTA: los nombres exactos de columnas del dataset se definen tras la exploración inicial.
Puedes usar `COLUMN_MAP` para estandarizar nombres si el dataset cambia.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, Optional, Tuple

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class CleanConfig:
    """Configurable knobs for cleaning."""
    # columnas que deberían ser fechas (si existen)
    date_cols: Tuple[str, ...] = ("fecha", "fecha_registro", "fecha_vencimiento")
    # columnas numéricas (si existen)
    numeric_cols: Tuple[str, ...] = ("cantidad", "precio", "valor")
    # columnas de texto que conviene normalizar
    text_cols: Tuple[str, ...] = ("medicamento", "producto", "eps", "departamento", "municipio")


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normaliza nombres de columnas (minúsculas, sin espacios extremos)."""
    out = df.copy()
    out.columns = [c.strip().lower().replace(" ", "_") for c in out.columns]
    return out


def parse_dates(df: pd.DataFrame, cols: Iterable[str]) -> pd.DataFrame:
    """Convierte columnas a datetime cuando existan."""
    out = df.copy()
    for c in cols:
        if c in out.columns:
            out[c] = pd.to_datetime(out[c], errors="coerce")
    return out


def coerce_numeric(df: pd.DataFrame, cols: Iterable[str]) -> pd.DataFrame:
    """Convierte columnas a numérico cuando existan."""
    out = df.copy()
    for c in cols:
        if c in out.columns:
            out[c] = pd.to_numeric(out[c], errors="coerce")
    return out


def normalize_text(df: pd.DataFrame, cols: Iterable[str]) -> pd.DataFrame:
    """Normaliza texto: strip, mayúsculas/minúsculas, etc."""
    out = df.copy()
    for c in cols:
        if c in out.columns:
            out[c] = (
                out[c]
                .astype("string")
                .str.strip()
                .str.replace(r"\s+", " ", regex=True)
            )
    return out


def report_nulls(df: pd.DataFrame) -> pd.Series:
    """Devuelve conteo de nulos por columna (útil para el notebook)."""
    return df.isna().sum().sort_values(ascending=False)


def drop_high_null_cols(df: pd.DataFrame, threshold: float = 0.9) -> pd.DataFrame:
    """Elimina columnas con demasiados nulos (porcentaje >= threshold)."""
    if not 0 <= threshold <= 1:
        raise ValueError("threshold debe estar entre 0 y 1")
    frac = df.isna().mean()
    cols_to_drop = frac[frac >= threshold].index.tolist()
    return df.drop(columns=cols_to_drop)


def iqr_clip(series: pd.Series, k: float = 1.5) -> pd.Series:
    """Recorta outliers por IQR (winsorizing simple)."""
    s = pd.to_numeric(series, errors="coerce")
    q1, q3 = s.quantile([0.25, 0.75])
    iqr = q3 - q1
    lo, hi = q1 - k * iqr, q3 + k * iqr
    return s.clip(lower=lo, upper=hi)


def clean_dataframe(df: pd.DataFrame, config: Optional[CleanConfig] = None) -> pd.DataFrame:
    """Pipeline básico de limpieza (ajustar en notebook 02-limpieza)."""
    config = config or CleanConfig()
    out = standardize_columns(df)
    out = parse_dates(out, config.date_cols)
    out = coerce_numeric(out, config.numeric_cols)
    out = normalize_text(out, config.text_cols)

    # ejemplo: eliminar columnas con demasiados nulos
    out = drop_high_null_cols(out, threshold=0.95)

    return out
