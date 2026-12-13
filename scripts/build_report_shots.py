"""Render report cover, contents and challenges shots for the demo video."""
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "docs" / "report.pdf"
OUT = ROOT / "docs" / "figures" / "stills"
OUT.mkdir(parents=True, exist_ok=True)

MATRIX = fitz.Matrix(2, 2)


def main():
    doc = fitz.open(PDF)

    cover = doc[0].get_pixmap(matrix=MATRIX)
    cover.save(OUT / "still_report_cover.png")

    contents = doc[2].get_pixmap(matrix=MATRIX)
    contents.save(OUT / "still_report_contents.png")

    page = doc[13]
    rect = page.rect
    clip = fitz.Rect(56, 340, rect.width - 56, 570)
    challenges = page.get_pixmap(matrix=MATRIX, clip=clip)
    challenges.save(OUT / "still_challenges.png")

    doc.close()
    print(f"saved shots to {OUT}")


if __name__ == "__main__":
    main()
