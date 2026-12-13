from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "docs" / "figures"

DATA_RAW.mkdir(parents=True, exist_ok=True)
DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
FIGURES.mkdir(parents=True, exist_ok=True)

SAMPLE_INTERVAL_MIN = 30
FORECAST_HOURS = 12
HORIZON_STEPS = FORECAST_HOURS * 60 // SAMPLE_INTERVAL_MIN
SEQ_LEN = 24
TARGET = "temperature_c"
FEATURES = ["temperature_c", "humidity_pct", "soil_moisture_pct"]

RANDOM_SEED = 42
