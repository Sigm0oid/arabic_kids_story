"""book.html: a self-contained RTL viewer (scroll / arrow keys) that also prints as a square KDP-size book.

No PDF step. In a browser: Cmd/Ctrl+P -> "Save as PDF" gives the same print file as before, when you need one."""

import html
import os
from pathlib import Path

from .config import ASSETS_DIR, BOOKS_DIR

FONT_BODY = "Noto Naskh Arabic"
FONT_TITLE = "Noto Kufi Arabic"


def _rel(from_dir, target):
    return Path(os.path.relpath(Path(target).resolve(), Path(from_dir).resolve())).as_posix()


def _font_face(book_dir):
    faces = []
    for fam, fname, weight in (
        (FONT_BODY, "NotoNaskhArabic-Regular.ttf", 400),
        (FONT_BODY, "NotoNaskhArabic-Bold.ttf", 700),
        (FONT_TITLE, "NotoKufiArabic-Regular.ttf", 400),
        (FONT_TITLE, "NotoKufiArabic-Bold.ttf", 700),
    ):
        p = ASSETS_DIR / "fonts" / fname
        if p.exists():
            faces.append(f"@font-face{{font-family:'{fam}';src:url('{_rel(book_dir, p)}');font-weight:{weight};}}")
    return "\n".join(faces)


def _css(cfg, book_dir):
    size = cfg["trim_in"] + 2 * cfg["bleed_in"]
    safe = cfg["bleed_in"] + 0.375
    return f"""
{_font_face(book_dir)}
:root {{ --ink:#2b2118; --paper:#fffdf7; }}
html,body {{ margin:0; padding:0; }}
body {{ font-family:'{FONT_BODY}','Geeza Pro','Amiri',serif; direction:rtl; background:#1d1b19; }}
.book {{ display:flex; flex-direction:column; align-items:center; gap:28px; padding:28px 12px; }}
.page {{ position:relative; width:min(92vw,760px); aspect-ratio:1/1; overflow:hidden; background:var(--paper);
  border-radius:10px; box-shadow:0 10px 40px rgba(0,0,0,.5); container-type:inline-size; }}
.art {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; }}
.text {{ position:absolute; left:6%; right:6%; bottom:6%; background:rgba(255,253,247,.92); border-radius:4cqw;
  padding:3cqw 4.5cqw; font-size:4.1cqw; line-height:1.95; text-align:center; color:var(--ink);
  box-shadow:0 .4cqw 2cqw rgba(0,0,0,.12); }}
.num {{ position:absolute; bottom:2%; left:50%; transform:translateX(-50%); font-size:1.6cqw; color:#6b5b4d;
  font-family:'{FONT_TITLE}',sans-serif; direction:ltr; }}
.cover .title {{ position:absolute; left:6%; right:6%; top:8%; font-family:'{FONT_TITLE}',sans-serif; font-weight:700;
  font-size:7.5cqw; line-height:1.5; text-align:center; color:var(--paper);
  text-shadow:0 .3cqw 1.3cqw rgba(0,0,0,.55),0 0 3cqw rgba(0,0,0,.35); }}
.cover .sub {{ position:absolute; left:20%; right:20%; bottom:7%; font-family:'{FONT_TITLE}',sans-serif; font-size:2.6cqw;
  text-align:center; color:var(--paper); background:rgba(43,33,24,.55); border-radius:3cqw; padding:1.4cqw 3cqw; }}
.plain {{ display:flex; align-items:center; justify-content:center; text-align:center; padding:11%; box-sizing:border-box; }}
.plain .big {{ font-family:'{FONT_TITLE}',sans-serif; font-size:5cqw; line-height:1.8; color:var(--ink); }}
.plain .small {{ font-size:3.2cqw; line-height:2; color:#5a4a3c; margin-top:6%; }}
.quote {{ margin:6% 2% 0; padding:3.5% 4.5%; border-radius:3cqw; background:#f3ead9; border:.2cqw solid #d9c7a3; }}
.quote .qtext {{ font-size:3.5cqw; line-height:2; color:var(--ink); }}
.quote .qsrc {{ font-size:2cqw; color:#7a6a5c; margin-top:2%; }}
.plain .tiny {{ font-size:1.7cqw; color:#8a7a6c; margin-top:9%; direction:ltr; font-family:'{FONT_TITLE}',sans-serif; }}
.nav {{ position:fixed; top:10px; left:10px; direction:ltr; font:13px/1.4 system-ui,sans-serif; color:#bbb;
  background:rgba(0,0,0,.45); padding:6px 10px; border-radius:8px; }}
.nav a {{ color:#ffd58a; text-decoration:none; }}
@media print {{
  @page {{ size:{size}in {size}in; margin:0; }}
  body {{ background:none; }}
  .book {{ display:block; padding:0; }}
  .nav {{ display:none; }}
  .page {{ width:{size}in; height:{size}in; aspect-ratio:auto; border-radius:0; box-shadow:none;
    page-break-after:always; break-after:page; }}
  .page:last-child {{ page-break-after:auto; }}
  .text {{ left:{safe}in; right:{safe}in; bottom:{safe}in; }}
}}
"""


def page_art(book_dir, name, art_dir="pages"):
    for ext in ("webp", "jpg", "jpeg", "png"):
        p = Path(book_dir) / art_dir / f"{name}.{ext}"
        if p.exists():
            return p
    return None


def build_html(cfg, story, book_dir, kid, art_dir="pages"):
    e = html.escape
    book_dir = Path(book_dir)

    def img(name):
        p = page_art(book_dir, name, art_dir)
        return f"<img class='art' src='{art_dir}/{p.name}' loading='lazy'>" if p else ""

    out = [
        f"<!doctype html><html lang='ar' dir='rtl'><head><meta charset='utf-8'><meta name='viewport' "
        f"content='width=device-width,initial-scale=1'><title>{e(story['title'])}</title>"
        f"<style>{_css(cfg, book_dir)}</style></head><body>",
        "<div class='nav'>&#8593;/&#8595; or scroll · Ctrl/Cmd+P to print · <a href='../index.html'>all books</a></div>",
        "<main class='book'>",
        f"<section class='page cover'>{img('cover')}<div class='title'>{e(story['title'])}</div>"
        f"<div class='sub'>قِصَّةٌ خَاصَّةٌ لِـ {e(kid['name_ar'])}</div></section>",
        f"<section class='page plain'><div><div class='big'>{e(story['title'])}</div>"
        f"<div class='small'>{e(story.get('dedication', ''))}</div></div></section>",
    ]
    for p in story["pages"]:
        name = f"page{p['n']:02d}"
        out.append(
            f"<section class='page' id='p{p['n']}'>{img(name)}"
            f"<div class='text'>{e(p['text'])}</div><div class='num'>{p['n']}</div></section>"
        )
    closing = story.get("closing") or {}
    q = (
        f"<div class='quote'><div class='qtext'>{e(closing['text'])}</div>"
        f"<div class='qsrc'>{e(closing.get('source', ''))}</div></div>" if closing.get("text") else ""
    )
    out.append(
        f"<section class='page plain'><div><div class='big'>{e(story.get('moral', ''))}</div>{q}"
        f"<div class='small'>تَمَّتْ بِحَمْدِ اللهِ</div>"
        f"<div class='tiny'>Made with love for {e(kid['name_en'])} · {e(story.get('meta', {}).get('date', ''))}</div>"
        "</div></section>"
    )
    out.append(
        "</main><script>document.addEventListener('keydown',e=>{const s=[...document.querySelectorAll('.page')];"
        "const i=s.findIndex(p=>p.getBoundingClientRect().top>-10);const k=e.key;"
        "if(k==='ArrowDown'||k==='ArrowRight'||k===' '){e.preventDefault();(s[i+1]||s[i])?.scrollIntoView({behavior:'smooth'})}"
        "if(k==='ArrowUp'||k==='ArrowLeft'){e.preventDefault();(s[i-1]||s[0])?.scrollIntoView({behavior:'smooth'})}});"
        "</script></body></html>"
    )
    return "\n".join(out)


def build_index(books):
    """books: list of (dir, story). Writes books/index.html with a cover grid."""
    e = html.escape
    cards = []
    for d, s in books:
        cover = page_art(d, "cover")
        src = f"{d.name}/pages/{cover.name}" if cover else ""
        meta = s.get("meta", {})
        cards.append(
            f"<a class='card' href='{d.name}/book.html'><img src='{src}' loading='lazy'><div class='t'>{e(s['title'])}</div>"
            f"<div class='m'>{e(meta.get('theme', ''))} · {e(meta.get('style', ''))} · {e(meta.get('date', ''))}</div></a>"
        )
    return (
        "<!doctype html><html lang='ar' dir='rtl'><head><meta charset='utf-8'><title>Books</title><style>"
        f"body{{margin:0;background:#1d1b19;color:#eee;font-family:'{FONT_TITLE}',system-ui,sans-serif;padding:24px}}"
        ".grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:18px}"
        ".card{display:block;background:#2a2725;border-radius:12px;overflow:hidden;color:#eee;text-decoration:none}"
        ".card img{width:100%;aspect-ratio:1;object-fit:cover;display:block}.t{padding:10px 12px 2px;font-size:17px}"
        ".m{padding:0 12px 12px;font-size:12px;color:#aaa;direction:ltr;text-align:right}</style></head><body>"
        f"<h1>الكُتُب</h1><div class='grid'>{''.join(cards)}</div></body></html>"
    )


def write_index():
    books = []
    for d in sorted(BOOKS_DIR.iterdir()) if BOOKS_DIR.exists() else []:
        sj = d / "story.json"
        if sj.exists():
            import json

            books.append((d, json.loads(sj.read_text(encoding="utf-8"))))
    out = BOOKS_DIR / "index.html"
    out.write_text(build_index(books), encoding="utf-8")
    return out


# ----------------------------------------------------------------------------- PDF (optional)

CHROME_CANDIDATES = [
    os.environ.get("CHROME_BIN"),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome",
]


def find_chrome():
    import shutil

    for c in CHROME_CANDIDATES:
        if c and (Path(c).is_file() or shutil.which(c)):
            return c if Path(c).is_file() else shutil.which(c)
    return None


def html_to_pdf(html_path, pdf_path):
    """book.html -> book.pdf with headless Chrome (same file you get from Ctrl+P). Returns None if no Chrome."""
    import subprocess

    chrome = find_chrome()
    if not chrome:
        return None
    html_path, pdf_path = Path(html_path).resolve(), Path(pdf_path).resolve()
    subprocess.run(
        [chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
         "--virtual-time-budget=15000", f"--print-to-pdf={pdf_path}", html_path.as_uri()],
        check=True, capture_output=True,
    )
    return pdf_path


def book_pdf(cfg, story, book_dir, kid):
    """PDF via a temporary print copy of the HTML whose art is JPEG: Chrome embeds JPEG as-is but
    re-encodes WebP losslessly, which makes the PDF 10x bigger."""
    import shutil

    from PIL import Image

    book_dir = Path(book_dir)
    if not find_chrome():
        return None
    tmp = book_dir / "_print"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir()
    for p in (book_dir / "pages").glob("*.*"):
        if p.suffix.lower() in (".jpg", ".jpeg"):
            shutil.copy(p, tmp / p.name)
        else:
            Image.open(p).convert("RGB").save(tmp / (p.stem + ".jpg"), "JPEG", quality=90)
    print_html = book_dir / "_print.html"
    print_html.write_text(build_html(cfg, story, book_dir, kid, art_dir="_print"), encoding="utf-8")
    try:
        return html_to_pdf(print_html, book_dir / "book.pdf")
    finally:
        print_html.unlink(missing_ok=True)
        shutil.rmtree(tmp, ignore_errors=True)
