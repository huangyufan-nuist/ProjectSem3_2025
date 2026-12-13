"""Lightweight LSTM for periodic temperature prediction."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from config import FIGURES, TARGET, RANDOM_SEED
from dataset import build_samples, time_split, load_frames, target_scaler, inverse_target

try:
    from tensorflow import keras
except ImportError as exc:
    raise SystemExit("TensorFlow is required for model_lstm.py") from exc


def main() -> None:
    keras.utils.set_random_seed(RANDOM_SEED)
    _, norm = load_frames()
    X, Y = build_samples(norm)
    X_train, X_test, Y_train, Y_test = time_split(X, Y)

    model = keras.Sequential([
        keras.layers.Input(shape=(X.shape[1], X.shape[2])),
        keras.layers.LSTM(16),
        keras.layers.Dense(Y.shape[1]),
    ])
    model.compile(optimizer="adam", loss="mse")
    history = model.fit(
        X_train, Y_train,
        epochs=30, batch_size=8, validation_split=0.15,
        verbose=2, shuffle=False,
    )

    pred = model.predict(X_test, verbose=0)
    min_v, max_v = target_scaler()
    y_true = inverse_target(Y_test, min_v, max_v)
    y_pred = inverse_target(pred, min_v, max_v)

    mae = np.mean(np.abs(y_true - y_pred))
    rmse = np.sqrt(np.mean((y_true - y_pred) ** 2))
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - y_true.mean()) ** 2)
    r2 = 1 - ss_res / ss_tot if ss_tot > 0 else float("nan")
    print(f"LSTM  MAE={mae:.3f}  RMSE={rmse:.3f}  R2={r2:.3f}")

    plt.figure(figsize=(10, 4))
    plt.plot(history.history["loss"], label="train loss")
    plt.plot(history.history["val_loss"], label="validation loss")
    plt.xlabel("Epoch")
    plt.ylabel("MSE")
    plt.title("LSTM training curve")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIGURES / "fig_lstm_loss.png", dpi=150)
    plt.close()

    sample = -1
    plt.figure(figsize=(10, 4))
    plt.plot(y_true[sample], label="ground truth")
    plt.plot(y_pred[sample], label="LSTM")
    plt.xlabel("Forecast step")
    plt.ylabel("Temperature (°C)")
    plt.title("LSTM 12-hour temperature forecast")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIGURES / "fig_lstm.png", dpi=150)
    plt.close()

    np.savez(FIGURES / "lstm_result.npz", y_true=y_true, y_pred=y_pred,
             mae=mae, rmse=rmse, r2=r2)


if __name__ == "__main__":
    main()
