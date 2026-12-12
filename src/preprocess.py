"""Denoise and normalize the sensor series. Outputs clean and normalized CSV."""
import json

import numpy as np
import pandas as pd

from config import DATA_RAW, DATA_PROCESSED, FEATURES

RAW = DATA_RAW / "sensor_data.csv"
CLEAN = DATA_PROCESSED / "clean.csv"
NORMALIZED = DATA_PROCESSED / "normalized.csv"
SCALER = DATA_PROCESSED / "scaler.json"

WINDOW = 5


def denoise(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    for col in FEATURES:
        out[col] = out[col].interpolate(method="time").ffill().bfill()
        out[col] = out[col].rolling(WINDOW, center=True, min_periods=1).median()
        out[col] = out[col].rolling(WINDOW, center=True, min_periods=1).mean()
    return out


def normalize(df: pd.DataFrame, mins: pd.Series, maxs: pd.Series) -> pd.DataFrame:
    return (df[FEATURES] - mins) / (maxs - mins)


def main() -> None:
    df = pd.read_csv(RAW, parse_dates=["timestamp"]).set_index("timestamp")
    clean = denoise(df)
    clean.to_csv(CLEAN)

    mins = clean[FEATURES].min()
    maxs = clean[FEATURES].max()
    norm = normalize(clean, mins, maxs)
    norm.insert(0, "timestamp", clean.index)
    norm.to_csv(NORMALIZED, index=False)

    with open(SCALER, "w") as f:
        json.dump({"min": mins.round(4).to_dict(), "max": maxs.round(4).to_dict()}, f, indent=2)
    print(f"Clean data: {CLEAN}")
    print(f"Normalized data: {NORMALIZED}")


if __name__ == "__main__":
    main()
