"""Builds the print-ready HTML (RTL Arabic) for a book, then PDF via Chrome or WeasyPrint."""

import html
import os
import shutil
import subprocess
from pathlib import Path

from .config import ASSETS_DIR

FONT_BODY = "Noto Naskh Arabic"
FONT_TITLE = "Noto Kufi Arabic"


def _font_face():
    faces = []
    for fam, fname, weight in (
        (FONT_BODY, "NotoNaskhArabic-Regular.ttf", 400),
        (FONT_BODY, "NotoNaskhArabic-Bold.ttf", 700),
        (FONT_TITLE, "NotoKufiArabic-Regular.ttf", 400),
        (FONT_TITLE, "NotoKufiArabic-Bold.ttf", 700),
    ):
        p = ASSETS_DIR / "fonts" / fname
        if p.exists():
            faces.append(
                f"@font-face{{font-family:'{fam}';src:url('{p.as_uri()}');font-weight:{weight};}}"
            )
    return "\n".join(faces)


def _css(cfg):
    size = cfg["trim_in"] + 2 * cfg["bleed_in"]
    safe = cfg["bleed_in"] + 0.375  # KDP wants >= 0.375in from the trim edge
    return f"""
{_font_face()}
@page {{ size: {size}in {size}in; margin: 0; }}
html, body {{ margin: 0; padding: 0; }}
body {{ font-family: '{FONT_BODY}', 'Geeza Pro', 'Amiri', serif; direction: rtl; }}
.page {{
  position: relative; width: {size}in; height: {size}in; overflow: hidden;
  page-break-after: always; break-after: page; background: #fffdf7;
}}
.page:last-child {{ page-break-after: auto; break-after: auto; }}
.art {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
.text {{
  position: absolute; left: {safe}in; right: {safe}in; bottom: {safe}in;
  background: rgba(255, 253, 247, 0.92); border-radius: 0.32in; padding: 0.28in 0.4in;
  font-size: 27pt; line-height: 1.95; text-align: center; color: #2b2118;
  box-shadow: 0 0.04in 0.18in rgba(0,0,0,0.12);
}}
.num {{
  position: absolute; bottom: {safe - 0.3:.3f}in; left: 50%; transform: translateX(-50%);
  font-size: 11pt; color: #6b5b4d; font-family: '{FONT_TITLE}', sans-serif; direction: ltr;
}}
.cover .title {{
  position: absolute; left: {safe}in; right: {safe}in; top: {safe + 0.2:.3f}in;
  font-family: '{FONT_TITLE}', sans-serif; font-weight: 700; font-size: 52pt; line-height: 1.5;
  text-align: center; color: #fffdf7; text-shadow: 0 0.03in 0.12in rgba(0,0,0,0.55), 0 0 0.3in rgba(0,0,0,0.35);
}}
.cover .sub {{
  position: absolute; left: {safe}in; right: {safe}in; bottom: {safe}in;
  font-family: '{FONT_TITLE}', sans-serif; font-size: 18pt; text-align: center; color: #fffdf7;
  background: rgba(43, 33, 24, 0.55); border-radius: 0.3in; padding: 0.12in 0.3in;
  margin: 0 1.2in; text-shadow: 0 0.02in 0.08in rgba(0,0,0,0.6);
}}
.plain {{ display: flex; align-items: center; justify-content: center; text-align: center; padding: 1in; box-sizing: border-box; }}
.plain .big {{ font-family: '{FONT_TITLE}', sans-serif; font-size: 34pt; line-height: 1.8; color: #2b2118; }}
.plain .small {{ font-size: 22pt; line-height: 2; color: #5a4a3c; margin-top: 0.5in; }}
.quote {{ margin: 0.55in 0.2in 0; padding: 0.3in 0.4in; border-radius: 0.3in; background: #f3ead9; border: 0.02in solid #d9c7a3; }}
.quote .qtext {{ font-size: 24pt; line-height: 2; color: #2b2118; }}
.quote .qsrc {{ font-size: 14pt; color: #7a6a5c; margin-top: 0.15in; }}
.plain .tiny {{ font-size: 12pt; color: #8a7a6c; margin-top: 0.8in; direction: ltr; font-family: '{FONT_TITLE}', sans-serif; }}
"""


def _page_art(book_dir, name):
    book_dir = Path(book_dir).resolve()
    for ext in ("png", "jpg", "jpeg", "webp"):
        p = book_dir / "pages" / f"{name}.{ext}"
        if p.exists():
            return p.as_uri()
    return None


def build_html(cfg, story, book_dir, kid):
    e = html.escape
    parts = [f"<!doctype html><html lang='ar' dir='rtl'><head><meta charset='utf-8'><style>{_css(cfg)}</style></head><body>"]

    # 1. Cover
    cover = _page_art(book_dir, "cover")
    parts.append("<section class='page cover'>")
    if cover:
        parts.append(f"<img class='art' src='{cover}'>")
    parts.append(f"<div class='title'>{e(story['title'])}</div>")
    parts.append(f"<div class='sub'>قِصَّةٌ خَاصَّةٌ لِـ {e(kid.get('name_ar') or kid['name_en'])}</div>")
    parts.append("</section>")

    # 2. Title / dedication page
    parts.append("<section class='page plain'><div>")
    parts.append(f"<div class='big'>{e(story['title'])}</div>")
    parts.append(f"<div class='small'>{e(story.get('dedication', ''))}</div>")
    parts.append("</div></section>")

    # 3. Story pages
    for p in story["pages"]:
        art = _page_art(book_dir, f"page{p['n']:02d}")
        parts.append("<section class='page'>")
        if art:
            parts.append(f"<img class='art' src='{art}'>")
        parts.append(f"<div class='text'>{e(p['text'])}</div>")
        parts.append(f"<div class='num'>{p['n']}</div>")
        parts.append("</section>")

    # 4. Last page: moral + Quran/hadith closing + colophon
    parts.append("<section class='page plain'><div>")
    parts.append(f"<div class='big'>{e(story.get('moral', ''))}</div>")
    closing = story.get("closing")
    if closing and closing.get("text"):
        parts.append("<div class='quote'>")
        parts.append(f"<div class='qtext'>{e(closing['text'])}</div>")
        if closing.get("source"):
            parts.append(f"<div class='qsrc'>{e(closing['source'])}</div>")
        parts.append("</div>")
    parts.append("<div class='small'>تَمَّتْ بِحَمْدِ اللهِ</div>")
    parts.append(f"<div class='tiny'>Made with love for {e(kid['name_en'])} · {e(story.get('meta', {}).get('date', ''))}</div>")
    parts.append("</div></section>")

    parts.append("</body></html>")
    return "\n".join(parts)


# ----------------------------------------------------------------------------- PDF

CHROME_CANDIDATES = [
    os.environ.get("CHROME_BIN"),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome",
    "google-chrome-stable",
    "chromium",
    "chromium-browser",
    "chrome",
]


def find_chrome():
    for c in CHROME_CANDIDATES:
        if not c:
            continue
        if Path(c).is_file():
            return c
        w = shutil.which(c)
        if w:
            return w
    return None


def html_to_pdf(html_path, pdf_path, engine="auto"):
    html_path, pdf_path = Path(html_path).resolve(), Path(pdf_path).resolve()
    chrome = find_chrome() if engine in ("auto", "chrome") else None
    if chrome:
        cmd = [
            chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
            "--allow-file-access-from-files", "--virtual-time-budget=10000",
            f"--print-to-pdf={pdf_path}", html_path.as_uri(),
        ]
        subprocess.run(cmd, check=True, capture_output=True)
        return "chrome"
    if engine in ("auto", "weasyprint"):
        try:
            from weasyprint import HTML  # pip install weasyprint
        except ImportError:
            HTML = None
        if HTML:
            HTML(filename=str(html_path)).write_pdf(str(pdf_path))
            return "weasyprint"
    raise SystemExit(
        "No PDF engine found. Install Google Chrome (or set CHROME_BIN) or `pip install weasyprint`."
    )
