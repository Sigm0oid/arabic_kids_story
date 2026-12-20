"""Paths, config.json, family.json and the data/*.json catalogs (themes, styles, places, closings)."""

import json
import os
from pathlib import Path

ROOT = Path(os.environ.get("AKS_ROOT", Path(__file__).resolve().parent.parent))
CONFIG_PATH = ROOT / "config.json"
FAMILY_PATH = ROOT / "family.json"
DATA_DIR = ROOT / "data"
BOOKS_DIR = ROOT / "books"
STYLES_DIR = ROOT / "styles"
CHARACTERS_DIR = ROOT / "characters"
ASSETS_DIR = ROOT / "assets"

DEFAULT_CONFIG = {
    "style": "watercolor",          # default style; `new --style` overrides per book
    "age_range": "2-4",
    "pages": 10,
    "tashkeel": True,
    "trim_in": 8.5,                 # print geometry, only used by the print CSS
    "bleed_in": 0.125,
    # Public Gemini API models. Flash is plenty for 10 short pages and ~10x cheaper than Pro.
    "text_model": "gemini-2.5-flash",
    "image_model": "gemini-2.5-flash-image",
    "tts_model": "gemini-2.5-flash-preview-tts",
    "tts_voice": "Kore",
    "video_model": "veo-3.1-fast-generate-preview",
    # Reference images are downscaled to this many px (longest side) before upload:
    # <=768 px = one 258-token tile instead of four.
    "ref_px": 768,
    "image_ext": "webp",            # page art is stored as WebP q82 (~180 KB a page); "jpg" also works
    "pdf": True,                    # also write book.pdf at the end of render (needs Chrome; silently skipped otherwise)
}


# ----------------------------------------------------------------------------- json


def load_json(path, default=None):
    path = Path(path)
    if not path.exists():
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


# ----------------------------------------------------------------------------- catalogs

_cache = {}


def catalog(name):
    """data/<name>.json plus optional data/<name>.local.json (your private additions, git-ignored)."""
    if name not in _cache:
        d = load_json(DATA_DIR / f"{name}.json", default={})
        d.update(load_json(DATA_DIR / f"{name}.local.json", default={}))
        d.pop("_comment", None)
        _cache[name] = d
    return _cache[name]


def _get(name, key, free_text_ok=False):
    items = catalog(name)
    if key in items:
        return dict(items[key], id=key)
    if free_text_ok:
        return None
    raise SystemExit(f"Unknown {name[:-1]} '{key}'. Known: {', '.join(items)}")


def get_style(key):
    return _get("styles", key)


def get_theme(key):
    """A theme id, or free text (then summary = the text, no fixed arc)."""
    t = _get("themes", key, free_text_ok=True)
    if t is None:
        t = {"id": slugify(key)[:30], "title_ar": "", "summary": key, "arc": "", "moral_ar": ""}
    return t


def get_place(key):
    """A place id, or free text."""
    p = _get("places", key, free_text_ok=True)
    if p is None:
        p = {"id": slugify(key)[:30], "name_en": key, "name_ar": key, "look": ""}
    return p


def get_closing(theme_id):
    return catalog("closings").get(theme_id)


def list_catalog(name, field):
    return "\n".join(f"  {k.ljust(14)} {v.get(field, '')}" for k, v in catalog(name).items())


# ----------------------------------------------------------------------------- family


def load_family():
    fam = load_json(FAMILY_PATH)
    fam.pop("_comment", None)
    for cid, c in fam.get("characters", {}).items():
        c.setdefault("id", cid)
        c.setdefault("name_en", cid.title())
        c.setdefault("name_ar", c["name_en"])
        c.setdefault("role", "friend")
        c.setdefault("look", c.get("description_en", ""))
        if c.get("photo"):
            p = Path(c["photo"])
            c["photo"] = str(p if p.is_absolute() else ROOT / p)
    fam.setdefault("groups", {})
    return fam


def expand_ids(fam, ids):
    """Expand group names (family.json -> groups) and drop duplicates, keeping order."""
    out = []
    for cid in ids:
        for x in fam["groups"].get(cid, [cid]):
            if x not in out:
                out.append(x)
    return out


def pick_characters(fam, ids):
    chars = fam["characters"]
    out = []
    for cid in expand_ids(fam, ids):
        if cid not in chars:
            raise SystemExit(f"Unknown character '{cid}'. Known: {', '.join(chars)}; groups: {', '.join(fam['groups'])}")
        out.append(chars[cid])
    return out


def cast_sheet(style_id):
    """The one reference image sent with every page call: characters/cast_sheet_<style>.(jpg|png)."""
    for ext in ("jpg", "jpeg", "png", "webp"):
        p = CHARACTERS_DIR / f"cast_sheet_{style_id}.{ext}"
        if p.exists():
            return p
    return None


def sheet_path(style_id, cid):
    d = CHARACTERS_DIR / cid
    for ext in ("jpg", "png"):
        p = d / f"sheet_{style_id}.{ext}"
        if p.exists():
            return p
    return d / f"sheet_{style_id}.jpg"


def check_place(chars, place, force=False):
    """Characters can carry only_places / never_places (place ids). Refuse impossible casts unless --force."""
    bad = [c["id"] for c in chars
           if place["id"] in c.get("never_places", []) or (c.get("only_places") and place["id"] not in c["only_places"])]
    if bad:
        msg = f"{', '.join(bad)} never appear(s) at '{place['id']}' (see family.json). Pick another --place or --with."
        if not force:
            raise SystemExit(msg)
        print("  warning: " + msg)


def slugify(text):
    keep = "".join(ch if ch.isalnum() else "-" for ch in text.lower())
    while "--" in keep:
        keep = keep.replace("--", "-")
    return keep.strip("-") or "book"
