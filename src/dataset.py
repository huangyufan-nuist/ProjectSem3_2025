"""Shared time-series sample building."""
import json

import numpy as np
import pandas as pd

from config import DATA_PROCESSED, FEATURES, TARGET, SEQ_LEN, HORIZON_STEPS

CLEAN = DATA_PROCESSED / "clean.csv"
NORMALIZED = DATA_PROCESSED / "normalized.csv"
SCALER = DATA_PROCESSED / "scaler.json"


def load_frames():
    clean = pd.read_csv(CLEAN, parse_dates=["timestamp"]).set_index("timestamp")
    norm = pd.read_csv(NORMALIZED, parse_dates=["timestamp"]).set_index("timestamp")
    return clean, norm


def build_samples(norm: pd.DataFrame, seq_len: int = SEQ_LEN, horizon: int = HORIZON_STEPS):
    data = norm[FEATURES].to_numpy(dtype=float)
    y_all = norm[TARGET].to_numpy(dtype=float)
    X, Y = [], []
    for i in range(len(data) - seq_len - horizon + 1):
        X.append(data[i:i + seq_len])
        Y.append(y_all[i + seq_len:i + seq_len + horizon])
    return np.asarray(X), np.asarray(Y)


def time_split(X, Y, train_ratio: float = 0.8):
    cut = int(len(X) * train_ratio)
    return X[:cut], X[cut:], Y[:cut], Y[cut:]


def target_scaler():
    with open(SCALER) as f:
        scaler = json.load(f)
    return scaler["min"][TARGET], scaler["max"][TARGET]


def inverse_target(values, min_v, max_v):
    return values * (max_v - min_v) + min_v
