"""Project paths, config.json and family.json handling."""

import json
import os
from pathlib import Path

ROOT = Path(os.environ.get("AKS_ROOT", Path(__file__).resolve().parent.parent))
CONFIG_PATH = ROOT / "config.json"
FAMILY_PATH = ROOT / "family.json"
BOOKS_DIR = ROOT / "books"
STYLES_DIR = ROOT / "styles"
CHARACTERS_DIR = ROOT / "characters"
ASSETS_DIR = ROOT / "assets"

DEFAULT_CONFIG = {
    # Chosen once with `story.py styles` / `story.py set-style`; kept for every book.
    "style": None,
    # Audience and book length.
    "age_range": "2-4",
    "pages": 10,
    "tashkeel": True,
    # Print geometry (inches). 8.5x8.5 trim is the standard square KDP size.
    "trim_in": 8.5,
    "bleed_in": 0.125,
    # Public Gemini API model names (change here when Google ships new ones).
    "text_model": "gemini-2.5-pro",
    "image_model": "gemini-2.5-flash-image",
    # Optional: the kid's reading language. Only "ar" (Modern Standard Arabic) is implemented.
    "language": "ar",
}


def load_json(path, default=None):
    if not Path(path).exists():
        if default is None:
            raise SystemExit(f"Missing {path}. Copy the .example file next to it and edit it.")
        return json.loads(json.dumps(default))
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def load_config():
    cfg = dict(DEFAULT_CONFIG)
    cfg.update(load_json(CONFIG_PATH, default={}))
    return cfg


def save_config(cfg):
    save_json(CONFIG_PATH, cfg)


def load_family():
    fam = load_json(FAMILY_PATH)
    chars = fam.get("characters", {})
    for cid, c in chars.items():
        c.setdefault("id", cid)
        c.setdefault("name_en", cid.title())
        c.setdefault("role", "friend")
        c.setdefault("description_en", "")
        if c.get("photo"):
            p = Path(c["photo"])
            c["photo"] = str(p if p.is_absolute() else ROOT / p)
    return fam


def pick_characters(family, ids):
    chars = family["characters"]
    out = []
    for cid in ids:
        if cid not in chars:
            raise SystemExit(f"Unknown character '{cid}'. Known: {', '.join(chars)}")
        out.append(chars[cid])
    return out


def slugify(text):
    keep = "".join(ch if ch.isalnum() else "-" for ch in text.lower())
    while "--" in keep:
        keep = keep.replace("--", "-")
    return keep.strip("-") or "book"
