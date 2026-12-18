"""Gemini client helpers: story writing (text) and illustration (Nano Banana)."""

import json
import mimetypes
import os
import time
from pathlib import Path

from . import styles as styles_mod

_client = None


def client():
    global _client
    if _client is None:
        try:
            from google import genai  # pip install google-genai
        except ImportError as e:
            raise SystemExit("pip install google-genai") from e
        key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        if not key:
            raise SystemExit("Set GEMINI_API_KEY (https://aistudio.google.com/apikey).")
        _client = genai.Client(api_key=key)
    return _client


def _retry(fn, tries=4):
    delay = 3
    for i in range(tries):
        try:
            return fn()
        except Exception as e:  # noqa: BLE001 - transient API errors (429/503) are common
            if i == tries - 1:
                raise
            print(f"    retry {i + 1}/{tries - 1} after error: {str(e)[:120]}")
            time.sleep(delay)
            delay *= 2


# ----------------------------------------------------------------------------- text

STORY_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "dedication": {"type": "string"},
        "cover_scene": {"type": "string"},
        "moral": {"type": "string"},
        "pages": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "text": {"type": "string"},
                    "scene": {"type": "string"},
                    "characters": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["text", "scene", "characters"],
            },
        },
    },
    "required": ["title", "dedication", "cover_scene", "moral", "pages"],
}


def _character_block(chars):
    lines = []
    for c in chars:
        lines.append(
            f"- id `{c['id']}`: {c.get('name_ar') or c['name_en']} ({c['name_en']}), role: {c['role']}"
            + (f", age {c['age']}" if c.get("age") else "")
            + (f". {c['description_en']}" if c.get("description_en") else "")
        )
    return "\n".join(lines)


def write_story(cfg, kid, chars, theme, setting, extra=""):
    n_pages = int(cfg["pages"])
    tashkeel = (
        "Write EVERY word with full tashkeel (complete diacritics: fatha, damma, kasra, sukun, shadda, tanwin), "
        "like printed children's books."
        if cfg.get("tashkeel", True)
        else "Do not add tashkeel."
    )
    prompt = f"""You are an award-winning author of Arabic picture books for toddlers.

Write an original story in Modern Standard Arabic (الفصحى المبسطة) for a child aged {cfg['age_range']}.
The hero is {kid.get('name_ar') or kid['name_en']} ({kid['name_en']}), a {kid.get('gender', 'child')} aged {kid.get('age', 3)}.

Characters allowed in the story (use their Arabic names exactly as given):
{_character_block(chars)}

Theme: {theme['summary']}
Emotional arc to follow: {theme['arc']}
Setting: {setting}
{('Extra wishes from the parent: ' + extra) if extra else ''}

Rules:
- Exactly {n_pages} pages. Each page has 1 or 2 very short sentences (max 14 words total), concrete and sensory.
- Vocabulary a {cfg['age_range']} year old understands. Repetition and a small refrain are welcome. Gentle humour.
- {tashkeel}
- Pure Arabic: no Latin letters, no transliteration, no dialect. Names stay Arabic.
- Warm, safe, positive. The problem is small and solved with kindness. End happy and calm.
- Culturally natural for an Arab Muslim family (you may use الحمد لله / بسم الله naturally, never preachy).
- "title": short catchy Arabic title (with tashkeel). "dedication": one Arabic line to the child from mama and baba.
- "moral": one Arabic sentence for the last page.
- For each page, "scene": a precise ENGLISH illustration brief (1-3 sentences): who is in frame, what they do,
  expressions, place, time of day, key props, camera framing. Vary framing across pages (wide, medium, close-up).
  Refer to characters by their ids. Never put written text inside the scene.
- "characters": list of character ids visible on that page (only from the list above).
- "cover_scene": English brief for the cover: the hero smiling, the main setting, the key prop.
Return JSON only."""

    from google.genai import types

    def call():
        resp = client().models.generate_content(
            model=cfg["text_model"],
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=STORY_SCHEMA,
                temperature=1.0,
            ),
        )
        return json.loads(resp.text)

    story = _retry(call)
    story["pages"] = story["pages"][:n_pages]
    for i, p in enumerate(story["pages"], 1):
        p["n"] = i
    return story


# ----------------------------------------------------------------------------- images


def _image_part(path):
    from google.genai import types

    data = Path(path).read_bytes()
    mime = mimetypes.guess_type(str(path))[0] or "image/png"
    return types.Part.from_bytes(data=data, mime_type=mime)


def generate_image(cfg, prompt, refs=(), out_path=None, aspect="1:1"):
    """refs: list of (label, image_path). Returns PNG/JPEG bytes and writes out_path if given."""
    from google.genai import types

    contents = []
    for label, path in refs:
        contents.append(f"Reference image - {label}:")
        contents.append(_image_part(path))
    contents.append(prompt)

    def call(with_aspect=True):
        kwargs = {"response_modalities": ["IMAGE"]}
        if with_aspect:
            kwargs["image_config"] = types.ImageConfig(aspect_ratio=aspect)
        resp = client().models.generate_content(
            model=cfg["image_model"],
            contents=contents,
            config=types.GenerateContentConfig(**kwargs),
        )
        for part in resp.candidates[0].content.parts:
            if getattr(part, "inline_data", None) and part.inline_data.data:
                return part.inline_data.data
        raise RuntimeError("no image in response (safety block or empty answer)")

    try:
        data = _retry(call)
    except TypeError:
        data = _retry(lambda: call(with_aspect=False))
    if out_path:
        Path(out_path).parent.mkdir(parents=True, exist_ok=True)
        Path(out_path).write_bytes(data)
    return data


def character_sheet_prompt(style, char):
    who = f"{char['name_en']} ({char['role']}"
    who += f", age {char['age']})" if char.get("age") else ")"
    desc = char.get("description_en", "")
    likeness = (
        "Use the attached photo as the likeness reference: keep the real face shape, eyes, hair style and colour, "
        "skin tone and overall vibe, but redraw it fully as a picture-book character (no photo-realism). "
        if char.get("photo")
        else ""
    )
    return (
        f"{style['prompt']}\n\nCharacter design sheet for {who}. {desc}\n{likeness}"
        "Full body, standing, facing the viewer, friendly smile, simple everyday outfit that will stay the same in "
        "every page of the book. Plain soft cream background, no text, no labels, no multiple poses, one character only."
    )


def page_prompt(style, scene, chars):
    names = ", ".join(f"{c['name_en']} ({c['role']})" for c in chars) or "no characters"
    return (
        f"{style['prompt']}\n\nIllustrate this scene for a picture book page: {scene}\n"
        f"Characters in frame: {names}. Match them EXACTLY to their reference character sheets.\n"
        f"Match the colour palette and technique of the style reference image.\n{styles_mod.COMMON_IMAGE_RULES}"
    )
