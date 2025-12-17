"""
Funciones de visualización (Matplotlib + Seaborn).
Cada gráfico debe incluir título, ejes rotulados y leyenda si aplica.
"""
from __future__ import annotations

from typing import Optional

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def histograma(df: pd.DataFrame, col: str, bins: int = 30, title: Optional[str] = None) -> None:
    plt.figure()
    sns.histplot(df[col].dropna(), bins=bins)
    plt.title(title or f"Histograma de {col}")
    plt.xlabel(col)
    plt.ylabel("Frecuencia")
    plt.tight_layout()


def boxplot(df: pd.DataFrame, col: str, by: Optional[str] = None, title: Optional[str] = None) -> None:
    plt.figure()
    if by and by in df.columns:
        sns.boxplot(data=df, x=by, y=col)
        plt.xlabel(by)
        plt.xticks(rotation=45, ha="right")
    else:
        sns.boxplot(data=df, y=col)
        plt.xlabel("")
    plt.title(title or f"Boxplot de {col}")
    plt.ylabel(col)
    plt.tight_layout()


def barras(df: pd.DataFrame, col: str, top_n: int = 10, title: Optional[str] = None) -> None:
    plt.figure()
    vc = df[col].astype("string").value_counts().head(top_n)
    sns.barplot(x=vc.values, y=vc.index)
    plt.title(title or f"Top {top_n} categorías en {col}")
    plt.xlabel("Frecuencia")
    plt.ylabel(col)
    plt.tight_layout()


def heatmap_correlaciones(corr: pd.DataFrame, title: str = "Heatmap de correlaciones") -> None:
    plt.figure()
    if corr.empty:
        plt.title(title)
        plt.text(0.5, 0.5, "No hay columnas numéricas para correlación", ha="center", va="center")
        plt.axis("off")
        return
    sns.heatmap(corr, annot=False)
    plt.title(title)
    plt.tight_layout()


def linea_tiempo(df: pd.DataFrame, date_col: str, title: Optional[str] = None) -> None:
    """
    Serie temporal por conteo de registros.
    Requiere una columna de fecha parseada.
    """
    if date_col not in df.columns:
        raise KeyError(f"No existe la columna {date_col}")
    tmp = df[[date_col]].dropna().copy()
    tmp["fecha"] = pd.to_datetime(tmp[date_col], errors="coerce")
    tmp = tmp.dropna(subset=["fecha"])
    tmp["ym"] = tmp["fecha"].dt.to_period("M").dt.to_timestamp()

    counts = tmp.groupby("ym").size().rename("conteo")

    plt.figure()
    sns.lineplot(x=counts.index, y=counts.values)
    plt.title(title or f"Línea de tiempo (conteo) por {date_col}")
    plt.xlabel("Fecha")
    plt.ylabel("Conteo de registros")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
