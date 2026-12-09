"""Render writeup.md to writeup.pdf (US Letter) with headless Chrome, dropping the editor notes.

Run from this folder:  uv run --with markdown python build_pdf.py
Prints the page count, which must be 2 for the submission.
"""

import pathlib
import re
import subprocess

import markdown

HERE = pathlib.Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@page { size: Letter; margin: 0.6in 0.65in; }
body { font-family: "Times New Roman", Times, serif; font-size: 10pt; line-height: 1.18; color: #111; }
h1 { font-size: 15pt; margin: 0 0 4pt; line-height: 1.15; }
h2 { font-size: 11.5pt; margin: 6pt 0 3pt; }
p { orphans: 1; widows: 1; margin: 0 0 3pt; text-align: justify; hyphens: auto; }
ul { margin: 0 0 5pt; padding-left: 15pt; }
li { orphans: 1; widows: 1; margin: 0 0 1pt; text-align: justify; hyphens: auto; }
img { width: 80%; display: block; margin: 5pt auto 2pt; }
p:has(> img) { margin: 0; }
.refs { break-before: page; font-size: 9pt; }
.refs p { text-align: left; }
"""


def main():
    text = (HERE / "writeup.md").read_text()
    text = re.split(r"^---\s*\n+### Editor notes", text, flags=re.M)[0]
    body = markdown.markdown(text, extensions=["extra"])
    html = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'
    out_html = HERE / "writeup.html"
    out_html.write_text(html)
    out_pdf = HERE / "writeup.pdf"
    subprocess.run(
        [CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
         f"--print-to-pdf={out_pdf}", out_html.as_uri()],
        check=True, capture_output=True,
    )
    pages = len(re.findall(rb"/Type\s*/Page[^s]", out_pdf.read_bytes()))
    print(f"{out_pdf}: {pages} pages (must be 2)")


if __name__ == "__main__":
    main()
