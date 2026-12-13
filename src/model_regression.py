"""Direct multi-output linear regression for temperature forecast."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import Ridge

from config import FIGURES, TARGET
from dataset import build_samples, time_split, load_frames, target_scaler, inverse_target


def main() -> None:
    _, norm = load_frames()
    X, Y = build_samples(norm)
    X_train, X_test, Y_train, Y_test = time_split(X, Y)

    X_train_f = X_train.reshape(len(X_train), -1)
    X_test_f = X_test.reshape(len(X_test), -1)

    model = Ridge(alpha=1.0)
    model.fit(X_train_f, Y_train)
    pred = model.predict(X_test_f)

    min_v, max_v = target_scaler()
    y_true = inverse_target(Y_test, min_v, max_v)
    y_pred = inverse_target(pred, min_v, max_v)

    mae = np.mean(np.abs(y_true - y_pred))
    rmse = np.sqrt(np.mean((y_true - y_pred) ** 2))
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - y_true.mean()) ** 2)
    r2 = 1 - ss_res / ss_tot if ss_tot > 0 else float("nan")

    print(f"Linear regression  MAE={mae:.3f}  RMSE={rmse:.3f}  R2={r2:.3f}")

    sample = -1
    plt.figure(figsize=(10, 4))
    plt.plot(y_true[sample], label="ground truth")
    plt.plot(y_pred[sample], label="linear regression")
    plt.xlabel("Forecast step")
    plt.ylabel("Temperature (°C)")
    plt.title("Linear regression 12-hour temperature forecast")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FIGURES / "fig_regression.png", dpi=150)
    plt.close()

    np.savez(FIGURES / "regression_result.npz", y_true=y_true, y_pred=y_pred,
             mae=mae, rmse=rmse, r2=r2)


if __name__ == "__main__":
    main()
