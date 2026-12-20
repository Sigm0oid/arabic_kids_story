"""Image helpers: shrink reference images before upload, save art as JPEG, compose a cast sheet."""

import io
from pathlib import Path

from PIL import Image, ImageDraw


def shrink(path, max_px=768, quality=85):
    """Return (jpeg_bytes, 'image/jpeg') with the longest side <= max_px.

    Gemini bills ~258 tokens per 768x768 tile, so a 1024px reference costs 4 tiles and a 768px one costs 1."""
    im = Image.open(path).convert("RGB")
    im.thumbnail((max_px, max_px))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=quality, optimize=True)
    return buf.getvalue(), "image/jpeg"


def save_art(data, out_path, quality=None):
    """Write model output as WebP (q82), JPEG (q88) or PNG depending on out_path's suffix."""
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(io.BytesIO(data))
    ext = out_path.suffix.lower()
    if ext == ".png":
        im.save(out_path)
    elif ext == ".webp":
        im.convert("RGB").save(out_path, "WEBP", quality=quality or 82, method=6)
    else:
        im.convert("RGB").save(out_path, "JPEG", quality=quality or 88, optimize=True)
    return out_path


def compose_cast_sheet(sheets, out_path, cell=320, cols=5, bg=(250, 247, 240)):
    """Grid of individual character sheets -> one reference image (no API call)."""
    sheets = [Path(p) for p in sheets if Path(p).exists()]
    if not sheets:
        return None
    cols = min(cols, len(sheets))
    rows = (len(sheets) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cell, rows * cell), bg)
    for i, p in enumerate(sheets):
        im = Image.open(p).convert("RGB")
        im.thumbnail((cell - 16, cell - 16))
        x = (i % cols) * cell + (cell - im.width) // 2
        y = (i // cols) * cell + (cell - im.height) // 2
        canvas.paste(im, (x, y))
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, "JPEG", quality=90)
    return out_path


def contact_sheet(images, out_path, cell=360, cols=4, labels=None):
    """Thumbnail grid of a book's pages (quick visual check without opening 11 files)."""
    images = [Path(p) for p in images if Path(p).exists()]
    if not images:
        return None
    cols = min(cols, len(images))
    rows = (len(images) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cell, rows * cell), (30, 30, 30))
    d = ImageDraw.Draw(canvas)
    for i, p in enumerate(images):
        im = Image.open(p).convert("RGB")
        im.thumbnail((cell - 12, cell - 12))
        x, y = (i % cols) * cell + 6, (i // cols) * cell + 6
        canvas.paste(im, (x, y))
        d.text((x + 6, y + 6), (labels or [p.stem] * len(images))[i], fill=(255, 255, 255))
    canvas.save(out_path, "JPEG", quality=80)
    return out_path
