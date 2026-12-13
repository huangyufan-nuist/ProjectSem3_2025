"""Render still frame images for the demo video from local files."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import openpyxl

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "docs" / "burndown.xlsx"
CSV = ROOT / "data" / "processed" / "clean.csv"
OUT = ROOT / "docs" / "figures" / "stills"
OUT.mkdir(parents=True, exist_ok=True)

W, H = 19.2, 10.8


def wrap(text, width, max_lines=2):
    words = str(text).split()
    lines, cur = [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= width:
            cur = (cur + " " + w).strip()
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip() + "…"
    return "\n".join(lines)


def is_formula(row):
    return any(isinstance(c, str) and c.startswith("=") for c in row)


def draw_table(title, headers, rows, widths, out, fontsize=10,
               wrap_width=34, line_scale=2.2, max_lines=2):
    rows = [r for r in rows if not is_formula(r) and any(c is not None for c in r)]
    fig, ax = plt.subplots(figsize=(W, H), dpi=100)
    ax.axis("off")
    ax.set_title(title, fontsize=20, fontweight="bold", pad=18)
    body = [[wrap(c, wrap_width, max_lines) if c is not None else "" for c in r] for r in rows]
    table = ax.table(cellText=body, colLabels=headers, loc="center",
                     colWidths=widths, cellLoc="left")
    table.auto_set_font_size(False)
    table.set_fontsize(fontsize)
    table.scale(1, line_scale)
    for (r, c), cell in table.get_celld().items():
        cell.set_edgecolor("#cccccc")
        cell.set_height(cell.get_height() * 1.15)
        if r == 0:
            cell.set_facecolor("#1e3a5f")
            cell.set_text_props(color="white", fontweight="bold")
        else:
            cell.set_facecolor("#f5f7fa" if r % 2 else "white")
    fig.savefig(out, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"saved {out}")


def product_backlog():
    wb = openpyxl.load_workbook(XLSX)
    ws = wb["Product Backlog"]
    rows = list(ws.iter_rows(min_row=2, values_only=True))
    headers = ["ID", "Epic", "User Story", "Points", "Priority", "Status", "Hours", "Role"]
    widths = [0.08, 0.13, 0.34, 0.08, 0.1, 0.1, 0.08, 0.14]
    draw_table("Product Backlog", headers, rows, widths,
               OUT / "still_product_backlog.png", fontsize=9, wrap_width=38,
               line_scale=2.3, max_lines=2)


def sprint_backlog():
    wb = openpyxl.load_workbook(XLSX)
    ws = wb["Sprint Backlog"]
    all_rows = list(ws.iter_rows(values_only=True))
    rows = [r for r in all_rows[5:] if r[0]]
    headers = ["ID", "Selected User Story", "Tasks", "Est. Hours", "Actual Hours", "Status"]
    widths = [0.09, 0.24, 0.35, 0.12, 0.12, 0.12]
    draw_table("Sprint Backlog", headers, rows, widths,
               OUT / "still_sprint_backlog.png", fontsize=9, wrap_width=28,
               line_scale=2.0, max_lines=2)


def csv_head():
    lines = CSV.read_text(encoding="utf-8").splitlines()
    headers = lines[0].split(",")
    rows = []
    for line in lines[1:6]:
        vals = line.split(",")
        rows.append([vals[0], f"{float(vals[1]):.2f}", f"{float(vals[2]):.2f}", f"{float(vals[3]):.2f}"])
    widths = [0.34, 0.22, 0.22, 0.22]
    draw_table("Cleaned Sensor Data (first rows)", headers, rows, widths,
               OUT / "still_csv_head.png", fontsize=12, wrap_width=20,
               line_scale=1.6, max_lines=1)


def code_tree():
    src = sorted(p.name for p in (ROOT / "src").glob("*.py"))
    scripts = sorted(p.name for p in (ROOT / "scripts").glob("*.py"))
    fig, ax = plt.subplots(figsize=(W, H), dpi=100)
    ax.axis("off")
    ax.set_title("Repository Source Files", fontsize=20, fontweight="bold", pad=18)
    ax.text(0.08, 0.82, "src/", fontsize=16, fontweight="bold", color="#1e3a5f")
    ax.text(0.08, 0.74, "\n".join(src), fontsize=13, va="top", family="monospace")
    ax.text(0.55, 0.82, "scripts/", fontsize=16, fontweight="bold", color="#1e3a5f")
    ax.text(0.55, 0.74, "\n".join(scripts), fontsize=13, va="top", family="monospace")
    fig.savefig(OUT / "still_code_tree.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved still_code_tree.png")


def main():
    product_backlog()
    sprint_backlog()
    csv_head()
    code_tree()


if __name__ == "__main__":
    sys.exit(main())
