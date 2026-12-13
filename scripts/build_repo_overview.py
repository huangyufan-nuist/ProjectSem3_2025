"""Generate a clean English repository overview figure for the report."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "figures" / "fig_repo_placeholder.png"

ITEMS = [
    ("folder", "data/"),
    ("folder", "docs/"),
    ("folder", "scripts/"),
    ("folder", "src/"),
    ("file", ".gitignore"),
    ("file", "README.md"),
    ("file", "requirements.txt"),
]

ABOUT = ("Raspberry Pi soil moisture monitoring and temperature "
         "trend prediction, managed with a single sprint of ten working days.")


def main() -> None:
    fig, ax = plt.subplots(figsize=(12, 7), dpi=150)
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    ax.text(0.06, 0.9, "ProjectSem3_2025", fontsize=20, fontweight="bold",
            color="#1e3a5f", va="center")
    ax.text(0.06, 0.82, "Public repository  ·  main branch", fontsize=12,
            color="#555555", va="center")

    y = 0.76
    for kind, name in ITEMS:
        icon = "▸" if kind == "folder" else "•"
        color = "#1e3a5f" if kind == "folder" else "#333333"
        ax.text(0.08, y, icon, fontsize=13, color=color, va="center")
        ax.text(0.13, y, name, fontsize=13, family="monospace",
                color="#222222", va="center")
        y -= 0.078

    ax.text(0.62, 0.76, "About", fontsize=13, fontweight="bold",
            color="#1e3a5f", va="center")
    wrapped = "\n".join(
        ABOUT[i:i + 42] for i in range(0, len(ABOUT), 42)
    )
    ax.text(0.62, 0.64, wrapped, fontsize=11, color="#333333",
            va="top", linespacing=1.6)

    fig.savefig(OUT, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"saved {OUT}")


if __name__ == "__main__":
    main()
