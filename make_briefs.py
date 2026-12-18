"""Builds one illustration brief per book (for the image-generator subagents) from story.json."""

import json
import sys
from pathlib import Path

STYLE = (
    "Classic children's picture book watercolor illustration, soft wet-on-wet washes, gentle pencil outlines, "
    "warm pastel palette, visible paper texture, cozy and tender mood, cute rounded characters with big sparkly eyes, "
    "modern European picture-book look."
)
RULES = (
    "All images SQUARE (1:1), full-frame scenes filling the whole canvas edge to edge (no borders, no vignettes, "
    "no circles, no split panels). Absolutely no text, letters, numbers, speech bubbles, watermarks or signatures. "
    "Keep the bottom quarter of every image simple and uncluttered (soft floor/grass/sky wash only) because Arabic "
    "text will be printed over it. Friendly, safe, warm; nothing scary."
)
CAST = {
    "omar": "Omar: 3-year-old boy, light-brown skin, short dark curly hair, big brown eyes, round cheeks, red t-shirt, blue shorts, white sneakers.",
    "spidey": "Spidey: a soft plush T-rex dinosaur toy in a Spider-Man costume (red body with thin black spider-web lines, blue belly, blue back stripe and tail, small black spider on the chest, big round green eyes with white rims, two tiny white teeth). A toy; it never moves on its own.",
    "mama": "Mama: warm smiling mother, soft lilac hijab, long beige cardigan, cream trousers.",
    "baba": "Baba: tall father, short dark hair, trimmed beard, round glasses, light-blue casual shirt, beige trousers.",
    "laura": "Laura (teacher): long straight light-brown hair, black rectangular glasses, purple t-shirt, dark trousers.",
    "sarah": "Sarah (teacher): shoulder-length wavy blonde hair, bright smile, black sweater, jeans.",
    "johanna": "Johanna (teacher): long wavy red hair, grey top, dark trousers, soft smile.",
    "romeo": "Romeo (friend): 3-year-old boy, fair skin, short straight brown hair, freckles, green t-shirt, grey trousers.",
    "phibi": "Phibi (friend): 3-year-old girl, dark skin, two curly puff pigtails with yellow bows, yellow dress with white dots, pink shoes.",
}


def brief(book_dir, sheet_path):
    story = json.loads((book_dir / "story.json").read_text(encoding="utf-8"))
    used = set(["omar"] + story["meta"]["with"])
    for p in story["pages"]:
        used.update(p["characters"])
    prefix = book_dir.name.split("-")[0]
    lines = [
        f"Illustrate a 2-4 year old children's picture book (book {prefix}). Generate 11 images and name them EXACTLY "
        f"b{prefix}_cover, b{prefix}_page01, b{prefix}_page02 ... b{prefix}_page10 (jpg or png, wherever generate_image saves them).",
        "",
        f"REFERENCE IMAGE (use it for EVERY image so faces, hair, clothes and the toy stay identical): {sheet_path}",
        "",
        f"STYLE (identical for every image): {STYLE}",
        "",
        f"HARD RULES: {RULES}",
        "",
        "CHARACTERS in this book (must match the reference sheet exactly):",
    ]
    lines += [f"- {CAST[c]}" for c in CAST if c in used]
    lines += ["", "IMAGES (style + rules + this scene):"]
    lines.append(f"b{prefix}_cover: {story['cover_scene']} Leave the top third fairly calm (sky/wall) for a title.")
    for p in story["pages"]:
        lines.append(f"b{prefix}_page{p['n']:02d}: {p['scene']}")
    lines += [
        "",
        "If an image contains text, a border, or a character clearly different from the sheet, regenerate that one once. "
        "Reply with the list of saved file paths (one per line) and anything you could not make.",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    root, sheet = Path(sys.argv[1]), sys.argv[2]
    for d in sorted(root.iterdir()):
        if (d / "story.json").exists():
            (d / "brief.txt").write_text(brief(d, sheet), encoding="utf-8")
            print(d / "brief.txt")
