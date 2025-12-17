"""
Script opcional para descargar el JSON y guardarlo como CSV RAW.
"""
from __future__ import annotations

import datetime as dt
from pathlib import Path

import pandas as pd
import requests

DATASET_URL = "https://www.datos.gov.co/resource/vwwf-4ftk.json"

def main(limit: int = 60000) -> None:
    # Nota: se puede usar $limit en la URL
    url = DATASET_URL + f"?$limit={limit}"
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    data = r.json()
    df = pd.DataFrame(data)

    out_dir = Path(__file__).resolve().parents[1] / "data" / "raw"
    out_dir.mkdir(parents=True, exist_ok=True)

    today = dt.date.today().isoformat()
    out_path = out_dir / f"vwwf-4ftk_raw_{today}.csv"
    df.to_csv(out_path, index=False, encoding="utf-8")
    print(f"Guardado: {out_path} (filas={len(df)}, cols={df.shape[1]})")

if __name__ == "__main__":
    main()
