"""Descriptive statistics and time-series visualization."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from config import DATA_RAW, DATA_PROCESSED, FIGURES, FEATURES

RAW = DATA_RAW / "sensor_data.csv"
CLEAN = DATA_PROCESSED / "clean.csv"
STATS = DATA_PROCESSED / "descriptive_stats.csv"


def main() -> None:
    raw = pd.read_csv(RAW, parse_dates=["timestamp"])
    clean = pd.read_csv(CLEAN, parse_dates=["timestamp"])

    stats = clean[FEATURES].describe().T[["mean", "std", "min", "50%", "max"]]
    stats.columns = ["mean", "std", "min", "median", "max"]
    stats["missing"] = raw[FEATURES].isna().sum()
    stats.round(3).to_csv(STATS)
    print(stats.round(3).to_string())

    plt.figure(figsize=(10, 4))
    plt.plot(raw["timestamp"], raw["humidity_pct"], alpha=0.35, label="raw humidity")
    plt.plot(clean["timestamp"], clean["humidity_pct"], label="denoised humidity")
    plt.plot(clean["timestamp"], clean["temperature_c"], label="temperature")
    plt.xlabel("Time")
    plt.ylabel("Value")
    plt.title("Temperature and humidity over time")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIGURES / "fig_timeseries.png", dpi=150)
    plt.close()

    labels = {
        "temperature_c": "Temperature (C)",
        "humidity_pct": "Humidity (%)",
        "soil_moisture_pct": "Soil Moisture (%)",
    }
    plt.figure(figsize=(10, 4))
    norm = pd.read_csv(DATA_PROCESSED / "normalized.csv", parse_dates=["timestamp"])
    for col in FEATURES:
        if norm[col].notna().any():
            plt.plot(norm["timestamp"], norm[col], label=labels[col])
    plt.xlabel("Time")
    plt.ylabel("Normalized value")
    plt.title("Normalized sensor series")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIGURES / "fig_normalized.png", dpi=150)
    plt.close()

    plt.figure(figsize=(6, 5))
    plt.scatter(clean["temperature_c"], clean["humidity_pct"], s=12, alpha=0.7)
    plt.xlabel("Temperature (C)")
    plt.ylabel("Humidity (%)")
    plt.title("Temperature versus humidity")
    plt.tight_layout()
    plt.savefig(FIGURES / "fig_scatter.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    main()
