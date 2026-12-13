"""Draw static page numbers at the bottom center of each PDF page."""
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "docs" / "report.pdf"


def main() -> None:
    doc = fitz.open(PDF)
    for index, page in enumerate(doc):
        if index == 0:
            continue
        label = str(index + 1)
        width = fitz.get_text_length(label, fontname="helv", fontsize=9)
        x = (page.rect.width - width) / 2
        y = page.rect.height - 32
        page.insert_text((x, y), label, fontsize=9, fontname="helv", color=(0, 0, 0))
    doc.save(PDF, incremental=True, encryption=fitz.PDF_ENCRYPT_KEEP)
    doc.close()
    print(f"Page numbers added to {PDF}")


if __name__ == "__main__":
    main()
