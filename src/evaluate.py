"""Compare regression and LSTM forecasts and export metrics."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from config import FIGURES, DATA_PROCESSED, TARGET


def metrics(y_true, y_pred):
    mae = float(np.mean(np.abs(y_true - y_pred)))
    rmse = float(np.sqrt(np.mean((y_true - y_pred) ** 2)))
    ss_res = float(np.sum((y_true - y_pred) ** 2))
    ss_tot = float(np.sum((y_true - y_true.mean()) ** 2))
    r2 = 1 - ss_res / ss_tot if ss_tot > 0 else float("nan")
    return {"MAE": round(mae, 3), "RMSE": round(rmse, 3), "R2": round(r2, 3)}


def main() -> None:
    reg = np.load(FIGURES / "regression_result.npz")
    lstm = np.load(FIGURES / "lstm_result.npz")

    table = pd.DataFrame({
        "Model": ["Linear Regression", "LSTM"],
        "MAE": [metrics(reg["y_true"], reg["y_pred"])["MAE"],
                metrics(lstm["y_true"], lstm["y_pred"])["MAE"]],
        "RMSE": [metrics(reg["y_true"], reg["y_pred"])["RMSE"],
                 metrics(lstm["y_true"], lstm["y_pred"])["RMSE"]],
        "R2": [metrics(reg["y_true"], reg["y_pred"])["R2"],
               metrics(lstm["y_true"], lstm["y_pred"])["R2"]],
    })
    table.to_csv(DATA_PROCESSED / "model_metrics.csv", index=False)
    print(table.to_string(index=False))

    result = {
        "linear_regression": metrics(reg["y_true"], reg["y_pred"]),
        "lstm": metrics(lstm["y_true"], lstm["y_pred"]),
    }
    with open(DATA_PROCESSED / "model_metrics.json", "w") as f:
        json.dump(result, f, indent=2)

    sample = -1
    plt.figure(figsize=(10, 4))
    plt.plot(reg["y_true"][sample], label="ground truth", linewidth=2)
    plt.plot(reg["y_pred"][sample], label="linear regression")
    plt.plot(lstm["y_pred"][sample], label="LSTM")
    plt.xlabel("Forecast step")
    plt.ylabel("Temperature (°C)")
    plt.title("Model comparison on the last test window")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIGURES / "fig_model_comparison.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    main()
