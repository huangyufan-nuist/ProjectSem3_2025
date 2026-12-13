"""Prepare a unified sensor CSV from mixed, simulated, local collected, or UCI public data."""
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
TARGET_DAYS = 14


def soil_curve(steps: int, rng: np.random.Generator) -> np.ndarray:
    t_hours = np.arange(steps) * SAMPLE_INTERVAL_MIN / 60.0
    soil = 60 * np.exp(-t_hours / 96) + 18 + 3 * np.sin(2 * np.pi * t_hours / 24)
    soil = soil + rng.normal(0, 1.0, steps)
    return np.clip(soil, 5, 100)


def simulate(days: int = TARGET_DAYS) -> pd.DataFrame:
    rng = np.random.default_rng(RANDOM_SEED)
    steps = days * 24 * 60 // SAMPLE_INTERVAL_MIN
    t_hours = np.arange(steps) * SAMPLE_INTERVAL_MIN / 60.0
    temp = 22 + 4 * np.sin(2 * np.pi * (t_hours - 9) / 24) + rng.normal(0, 0.4, steps)
    humidity = 58 - 12 * np.sin(2 * np.pi * (t_hours - 9) / 24) + rng.normal(0, 1.2, steps)
    humidity = np.clip(humidity, 20, 95)
    ts = pd.date_range("2025-11-01 08:00", periods=steps, freq=f"{SAMPLE_INTERVAL_MIN}min")
    df = pd.DataFrame({
        "timestamp": ts,
        "temperature_c": temp,
        "humidity_pct": humidity,
        "soil_moisture_pct": soil_curve(steps, rng),
    })
    df.loc[rng.integers(0, steps, 3), "humidity_pct"] = np.nan
    return df


def load_local(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["timestamp"])
    if "soil_digital" in df.columns:
        df["soil_moisture_pct"] = df["soil_digital"].map({0: 20.0, 1: 80.0})
    for col in ["temperature_c", "humidity_pct", "soil_moisture_pct"]:
        if col not in df.columns:
            df[col] = np.nan
    return df[["timestamp", "temperature_c", "humidity_pct", "soil_moisture_pct"]]


def _load_uci_raw() -> pd.DataFrame:
    local_csv = DATA_RAW / "energydata_complete.csv"
    if local_csv.exists():
        return pd.read_csv(local_csv, parse_dates=["date"])
    local_zip = DATA_RAW / "uci.zip"
    if local_zip.exists():
        raw = local_zip.read_bytes()
    else:
        with urllib.request.urlopen(UCI_URL, timeout=60) as resp:
            raw = resp.read()
        local_zip.write_bytes(raw)
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        csv_name = next(n for n in z.namelist() if n.endswith("energydata_complete.csv"))
        data = z.read(csv_name)
    return pd.read_csv(io.BytesIO(data), parse_dates=["date"])


def load_uci() -> pd.DataFrame:
    df = _load_uci_raw()
    return pd.DataFrame({
        "timestamp": df["date"],
        "temperature_c": df["T1"],
        "humidity_pct": df["RH_1"],
        "soil_moisture_pct": np.nan,
    })


def load_mixed() -> pd.DataFrame:
    """Temperature and humidity from UCI public data, soil moisture generated."""
    raw = _load_uci_raw().set_index("date")
    raw = raw.resample(f"{SAMPLE_INTERVAL_MIN}min").mean().dropna()
    steps = TARGET_DAYS * 24 * 60 // SAMPLE_INTERVAL_MIN
    raw = raw.head(steps)
    rng = np.random.default_rng(RANDOM_SEED)
    return pd.DataFrame({
        "timestamp": raw.index,
        "temperature_c": raw["T1"].values,
        "humidity_pct": raw["RH_1"].values,
        "soil_moisture_pct": soil_curve(len(raw), rng),
    })


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", choices=["mixed", "simulated", "local", "uci"], default="mixed")
    parser.add_argument("--file", type=Path, help="local collected CSV for source=local")
    args = parser.parse_args()

    if args.source == "mixed":
        df = load_mixed()
    elif args.source == "simulated":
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
