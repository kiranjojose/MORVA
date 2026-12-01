"""Build the research-summary PDF from paper/preliminary_summary.md with headless Chrome.

    uv run --with markdown python scripts/build_summary_pdf.py

Markdown is converted to a styled HTML file in a temporary folder (image paths made absolute), then printed to A4
by Google Chrome. Output: paper/Kiran_Jose_Puthussery_MORVA_Research_Summary.pdf.
"""

import argparse
import re
import subprocess
import tempfile
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "paper" / "preliminary_summary.md"
OUT = ROOT / "paper" / "Kiran_Jose_Puthussery_MORVA_Research_Summary.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@page { size: A4; margin: 18mm 18mm 20mm 18mm; }
body { font-family: Georgia, 'Times New Roman', serif; font-size: 10.5pt; line-height: 1.45; color: #1a1a1a; }
h1 { font-size: 20pt; line-height: 1.2; margin: 0 0 10px; }
h2 { font-size: 15pt; margin: 22px 0 8px; break-after: avoid; }
p { margin: 0 0 9px; }
blockquote { margin: 8px 24px; font-style: italic; }
ul, ol { margin: 0 0 9px; padding-left: 24px; }
li { margin-bottom: 2px; }
table { border-collapse: collapse; width: 100%; margin: 6px 0 12px; font-family: Helvetica, Arial, sans-serif;
        font-size: 8.5pt; break-inside: avoid; }
th { background: #e8edf3; font-weight: 600; }
th, td { padding: 4px 6px; border-bottom: 1px solid #d5dbe2; }
img { display: block; width: 100%; margin: 8px 0 4px; break-inside: avoid; }
p:has(img) { break-inside: avoid; break-after: avoid; }
p:has(+ table) { break-after: avoid; break-inside: avoid; }
a { color: #1f5fa8; }
code { font-size: 9pt; }
"""


def html(text: str, base: Path) -> str:
    body = markdown.markdown(text, extensions=["tables", "sane_lists"])
    body = re.sub(r'src="(?!https?:|file:)([^"]+)"', lambda m: f'src="{(base / m.group(1)).resolve().as_uri()}"', body)
    return f'<!doctype html><html><head><meta charset="utf-8"><title>paper.html</title><style>{CSS}</style></head>' \
           f"<body>{body}</body></html>"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--src", type=Path, default=SRC)
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args(argv)
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "paper.html"
        page.write_text(html(args.src.read_text(), args.src.parent), encoding="utf-8")
        subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={args.out}", page.as_uri()], check=True, capture_output=True)
    print("wrote", args.out)


if __name__ == "__main__":
    main()
