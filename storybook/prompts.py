"""Every prompt in one place. Short on purpose: the prompt is paid for on every call."""

IMAGE_RULES = (
    "Square 1:1, full-bleed, fills the whole canvas (no border, no vignette, no panels). "
    "No text, letters, numbers, speech bubbles or watermark. Keep the bottom quarter simple "
    "(plain floor/grass/sky) so text can be printed over it. Warm, safe, nothing scary. "
    "Characters must match the reference sheet exactly (face, hair, skin, clothes, proportions and relative sizes: a plush toy stays small, hand-sized)."
)


def cast_lines(chars, notes=True):
    out = []
    for c in chars:
        line = f"- {c['id']}: {c['name_ar']} ({c['name_en']}), {c['role']}. {c['look']}"
        if notes and c.get("note"):
            line += f" Rule: {c['note']}"
        out.append(line)
    return "\n".join(out)


def story_prompt(cfg, kid, chars, theme, place, extra=""):
    n = int(cfg["pages"])
    tashkeel = "Full tashkeel on every word." if cfg.get("tashkeel", True) else "No tashkeel."
    arc = f"\nArc: {theme['arc']}" if theme.get("arc") else ""
    moral = f"\nSuggested moral: {theme['moral_ar']}" if theme.get("moral_ar") else ""
    extra = f"\nParent's wishes: {extra}" if extra else ""
    return f"""Write an original Arabic picture-book story (الفصحى المبسطة) for a child aged {cfg['age_range']}.
Hero: {kid['name_ar']} ({kid['name_en']}), {kid.get('gender', 'child')}, {kid.get('age', 3)} years old.
Cast (use only these, Arabic names exactly as given):
{cast_lines(chars)}
Theme: {theme['summary']}{arc}{moral}
Place: {place['name_en']} ({place['name_ar']}). It is only the setting, not the subject.{extra}

Rules: exactly {n} pages; 1-2 short sentences per page (max 14 words), concrete and sensory, one idea per page,
a small refrain is welcome, gentle humour. {tashkeel} Pure Arabic, no Latin letters, no dialect.
Small problem, solved with kindness, calm happy ending. Natural for an Arab Muslim family (الحمد لله / بسم الله
only where it fits, never preachy). A plush toy never talks or moves by itself.
Output fields: title (short, with tashkeel), dedication (one line to the child from mama and baba), moral (one sentence),
cover_scene (English, 1 sentence), pages[]: text (Arabic), scene (English illustration brief, 1-2 sentences: who,
what they do, expression, where in the place, framing; vary wide/medium/close-up; refer to characters by id; no text in the
picture), characters (ids visible on the page)."""


STORY_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "dedication": {"type": "string"},
        "moral": {"type": "string"},
        "cover_scene": {"type": "string"},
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
    "required": ["title", "dedication", "moral", "cover_scene", "pages"],
}


def page_prompt(style, scene, chars, place, cover=False):
    who = "; ".join(f"{c['name_en']} ({c['look']})" for c in chars) or "no characters"
    where = f" Place: {place['look']}" if place.get("look") else ""
    extra = " Leave the top third calm (sky/wall) for the title." if cover else ""
    return f"{style['prompt']}\nScene: {scene}{extra}\nIn frame: {who}.{where}\n{IMAGE_RULES}"


def character_sheet_prompt(style, char):
    likeness = (
        "Use the attached photo for likeness (face shape, eyes, hair, skin tone) but redraw fully as a picture-book "
        "character, no photo-realism. " if char.get("photo") else ""
    )
    return (
        f"{style['prompt']}\nCharacter design sheet: {char['name_en']}, {char['role']}. {char['look']}\n{likeness}"
        "Full body, standing, facing the viewer, friendly smile, one character only, plain soft cream background, no text."
    )


def style_sample_prompt(style, kid):
    return (
        f"{style['prompt']}\nScene: {kid['name_en']} ({kid['look']}) sitting on a sunny rug laughing and building a tower "
        f"of colourful blocks, a plush toy next to them.\n{IMAGE_RULES}"
    )


def brief(story, chars, style, place, sheet):
    """One text brief to hand to any image-capable agent (no API key needed)."""
    lines = [
        f"Illustrate a picture book for ages 2-4. Save {len(story['pages']) + 1} square images named cover, page01 ... "
        f"page{len(story['pages']):02d} (jpg).",
        f"REFERENCE SHEET (attach to every call): {sheet}",
        f"STYLE: {style['prompt']}",
        f"RULES: {IMAGE_RULES}",
        f"PLACE: {place.get('look', place.get('name_en', ''))}",
        "CAST:",
        cast_lines(chars),
        "",
        f"cover: {story['cover_scene']} Leave the top third calm for the title.",
    ]
    lines += [f"page{p['n']:02d}: {p['scene']}" for p in story["pages"]]
    return "\n".join(lines)
