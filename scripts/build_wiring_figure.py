"""Generate the English wiring diagram for the report."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.config import FIGURES

LEFT_X, RIGHT_X = 0.06, 0.66
PANEL_W = 0.28
ROWS = [0.72, 0.50, 0.28]

LINES = [
    ("Pin 1\n3.3 V", "VCC", "#d62728", "3.3 V  to  VCC"),
    ("Pin 6\nGND", "GND", "#222222", "GND  to  GND"),
    ("Pin 11\nGPIO17", "DO", "#e6b800", "GPIO17  to  DO"),
]

fig, ax = plt.subplots(figsize=(12, 7), dpi=150)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

ax.text(0.5, 0.95, "Wiring: FC-28 Moisture Sensor to Raspberry Pi 5",
        ha="center", va="center", fontsize=16, fontweight="bold")

for x, title in ((LEFT_X, "Raspberry Pi 5 GPIO"), (RIGHT_X, "FC-28 Module")):
    ax.add_patch(Rectangle((x, 0.16), PANEL_W, 0.66, fill=False,
                           edgecolor="#333333", linewidth=1.5))
    ax.text(x + PANEL_W / 2, 0.78, title, ha="center", va="center",
            fontsize=13, fontweight="bold")

for (left, right, color, label), y in zip(LINES, ROWS):
    ax.text(LEFT_X + 0.05, y, left, ha="left", va="center", fontsize=11)
    ax.text(RIGHT_X + PANEL_W - 0.05, y, right, ha="right", va="center",
            fontsize=11, fontweight="bold")
    ax.plot([LEFT_X + PANEL_W, RIGHT_X], [y, y], color=color,
            linewidth=3, solid_capstyle="round")
    ax.text((LEFT_X + PANEL_W + RIGHT_X) / 2, y + 0.045, label,
            ha="center", va="bottom", fontsize=10, color=color)

ax.text(0.5, 0.08,
        "AO left unconnected (no ADC module). Probe electrodes inserted into potted plant soil.",
        ha="center", va="center", fontsize=10, color="#555555")

out = FIGURES / "fig_wiring_placeholder.png"
fig.savefig(out, bbox_inches="tight", facecolor="white")
print(f"saved {out}")
