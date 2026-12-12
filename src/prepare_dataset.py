"""Prepare a unified sensor CSV from simulated, local collected, or UCI public data."""
import argparse
import io
import zipfile
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

from config import DATA_RAW, SAMPLE_INTERVAL_MIN, RANDOM_SEED

UCI_URL = "https://archive.ics.uci.edu/static/public/374/appliances+energy+prediction.zip"
OUT = DATA_RAW / "sensor_data.csv"


def simulate(days: int = 14) -> pd.DataFrame:
    rng = np.random.default_rng(RANDOM_SEED)
    steps = days * 24 * 60 // SAMPLE_INTERVAL_MIN
    t_hours = np.arange(steps) * SAMPLE_INTERVAL_MIN / 60.0
    temp = 22 + 4 * np.sin(2 * np.pi * (t_hours - 9) / 24) + rng.normal(0, 0.4, steps)
    humidity = 58 - 12 * np.sin(2 * np.pi * (t_hours - 9) / 24) + rng.normal(0, 1.2, steps)
    soil = 60 * np.exp(-t_hours / 96) + 18 + 3 * np.sin(2 * np.pi * t_hours / 24) + rng.normal(0, 1.0, steps)
    soil = np.clip(soil, 5, 100)
    humidity = np.clip(humidity, 20, 95)
    ts = pd.date_range("2025-11-01 08:00", periods=steps, freq=f"{SAMPLE_INTERVAL_MIN}min")
    df = pd.DataFrame({
        "timestamp": ts,
        "temperature_c": temp,
        "humidity_pct": humidity,
        "soil_moisture_pct": soil,
    })
    df.loc[rng.integers(0, steps, 3), "humidity_pct"] = np.nan
    return df


def load_local(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["timestamp"])
    for col in ["temperature_c", "humidity_pct", "soil_moisture_pct"]:
        if col not in df.columns:
            df[col] = np.nan
    return df[["timestamp", "temperature_c", "humidity_pct", "soil_moisture_pct"]]


def load_uci() -> pd.DataFrame:
    with urllib.request.urlopen(UCI_URL, timeout=60) as resp:
        raw = resp.read()
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        csv_name = next(n for n in z.namelist() if n.endswith("energydata_complete.csv"))
        data = z.read(csv_name)
    df = pd.read_csv(io.BytesIO(data), parse_dates=["date"])
    out = pd.DataFrame({
        "timestamp": df["date"],
        "temperature_c": df["T1"],
        "humidity_pct": df["RH_1"],
        "soil_moisture_pct": np.nan,
    })
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", choices=["simulated", "local", "uci"], default="simulated")
    parser.add_argument("--file", type=Path, help="local collected CSV for source=local")
    args = parser.parse_args()

    if args.source == "simulated":
        df = simulate()
    elif args.source == "local":
        if not args.file:
            raise SystemExit("--file is required for source=local")
        df = load_local(args.file)
    else:
        df = load_uci()

    df = df.sort_values("timestamp").reset_index(drop=True)
    df.to_csv(OUT, index=False)
    print(f"Saved {len(df)} rows to {OUT}")
    print(df.describe().round(2).to_string())


if __name__ == "__main__":
    main()
