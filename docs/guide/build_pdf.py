#!/usr/bin/env python3
"""Builds the PDF of the OpenSkin Designer guide from the Markdown chapters.

    python docs/guide/build_pdf.py            # every language folder (en, it, ...)
    python docs/guide/build_pdf.py --lang en  # one language
    python docs/guide/build_pdf.py --out dist # output folder (default docs/guide/out)

One PDF per language folder: README.md (title page and contents) first, then the
chapters in file-name order. Links between chapters become links inside the PDF.
Needs: pip install markdown weasyprint
"""

import argparse
import datetime
import glob
import html
import os
import re

import markdown
from weasyprint import HTML

HERE = os.path.dirname(os.path.abspath(__file__))

CSS = """
@page { size: A4; margin: 18mm 16mm 20mm 16mm;
        @bottom-center { content: counter(page); font-size: 9pt; color: #777; } }
@page :first { @bottom-center { content: none; } }
body { font-family: "DejaVu Sans", "Segoe UI", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1d1d1d; }
h1 { font-size: 20pt; color: #0b3d63; border-bottom: 2px solid #0b3d63; padding-bottom: 4px; margin-top: 0; }
h2 { font-size: 14pt; color: #0b3d63; margin-top: 18px; }
h3 { font-size: 12pt; margin-top: 14px; }
section.chapter { page-break-before: always; }
section.cover h1 { font-size: 28pt; border: none; margin-top: 60mm; }
section.cover .meta { color: #555; margin-bottom: 18mm; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 12px; font-size: 9.5pt; }
th, td { border: 1px solid #c9d3dc; padding: 4px 6px; vertical-align: top; text-align: left; }
th { background: #e8eef4; }
code { font-family: "DejaVu Sans Mono", Consolas, monospace; font-size: 9pt; background: #f2f4f6; padding: 0 2px; }
pre { background: #f2f4f6; border: 1px solid #dde3e8; padding: 6px 8px; white-space: pre-wrap; font-size: 9pt; }
pre code { background: none; padding: 0; }
blockquote { border-left: 4px solid #9cb6cc; margin: 8px 0; padding: 2px 10px; color: #333; background: #f6f9fb; }
img { max-width: 100%; }
a { color: #0b5c99; text-decoration: none; }
"""

LINK = re.compile(r'href="(\d\d-[\w-]+|README)\.md(#[^"]*)?"')


def chapter_id(filename):
    return "ch-" + os.path.splitext(os.path.basename(filename))[0].lower()


def to_html(path):
    text = open(path, encoding="utf-8").read()
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    # chapter links -> anchors inside the PDF
    return LINK.sub(lambda m: 'href="#%s"' % chapter_id(m.group(1)), body)


def build(lang_dir, out_dir):
    lang = os.path.basename(lang_dir)
    readme = os.path.join(lang_dir, "README.md")
    chapters = sorted(f for f in glob.glob(os.path.join(lang_dir, "*.md")) if os.path.basename(f) != "README.md")
    parts = []
    if os.path.isfile(readme):
        parts.append('<section class="cover" id="%s">%s<p class="meta">%s</p></section>' % (
            chapter_id(readme), to_html(readme).replace("<h1>", "<h1>", 1),
            html.escape(datetime.date.today().isoformat())))
    for f in chapters:
        parts.append('<section class="chapter" id="%s">%s</section>' % (chapter_id(f), to_html(f)))
    document = "<html><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>" % (CSS, "\n".join(parts))
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "OpenSkinDesigner-Guide-%s.pdf" % lang)
    # base_url = the language folder, so ../images/x.png works as in the Markdown
    HTML(string=document, base_url=lang_dir + os.sep).write_pdf(target)
    print("written", target, "(%d chapters)" % len(chapters))
    return target


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", help="language folder, e.g. en")
    ap.add_argument("--out", default=os.path.join(HERE, "out"))
    a = ap.parse_args()
    langs = [os.path.join(HERE, a.lang)] if a.lang else sorted(
        d for d in glob.glob(os.path.join(HERE, "*")) if os.path.isdir(d) and os.path.isfile(os.path.join(d, "README.md")))
    for d in langs:
        build(d, a.out)


if __name__ == "__main__":
    main()
