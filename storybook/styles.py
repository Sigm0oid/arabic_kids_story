"""The 5 drawing styles. One is chosen once (config.json -> style) and reused for every book.

All five are picked to be bright, friendly and readable for 2-4 year olds.
"""

STYLES = {
    "watercolor": {
        "name": "Soft watercolor storybook",
        "prompt": (
            "Classic children's picture book watercolor illustration, soft wet-on-wet washes, gentle pencil "
            "outlines, warm pastel palette, visible paper texture, cozy and tender mood, cute rounded characters "
            "with big sparkly eyes, in the spirit of modern European picture books."
        ),
    },
    "flat": {
        "name": "Bold flat cartoon (TV-show look)",
        "prompt": (
            "Bold flat vector cartoon illustration for toddlers in the spirit of modern preschool TV shows, thick clean "
            "outlines, big expressive eyes, huge friendly smiles, bright saturated candy colors, simple rounded shapes, "
            "minimal shading, playful and energetic."
        ),
    },
    "3d": {
        "name": "3D animated-movie look",
        "prompt": (
            "Adorable 3D animated feature-film style render, soft subsurface skin, big round eyes with catchlights, "
            "chunky toddler proportions, glossy toys, warm cinematic lighting, vibrant colors, shallow depth of field, "
            "polished family-movie look."
        ),
    },
    "clay": {
        "name": "Claymation / plasticine",
        "prompt": (
            "Charming handmade claymation-style scene, plasticine characters with soft matte surfaces and tiny "
            "fingerprints, chunky rounded shapes, felt and cardboard props, soft studio lighting, bright cheerful "
            "colors, playful stop-motion feel."
        ),
    },
    "kawaii": {
        "name": "Kawaii chibi cuteness",
        "prompt": (
            "Super cute kawaii chibi illustration, characters with oversized heads, tiny bodies, huge shiny eyes and "
            "rosy cheeks, pastel rainbow palette, little sparkles and hearts in the air, soft thick outlines, sticker-like "
            "clean shapes, extremely sweet and joyful."
        ),
    },
}

COMMON_IMAGE_RULES = (
    "Square composition. Children's picture book page for ages 2 to 4. "
    "Absolutely no text, no letters, no numbers, no speech bubbles, no watermark, no signature. "
    "Keep the bottom quarter of the image simple and uncluttered (soft background only) so that text can be "
    "printed over it. Characters must keep the exact same face, hair, skin tone, clothes and proportions as in "
    "the reference character sheets. Friendly, safe, warm atmosphere; nothing scary."
)


def get_style(key):
    if key not in STYLES:
        raise SystemExit(f"Unknown style '{key}'. Choose one of: {', '.join(STYLES)}")
    return dict(STYLES[key], id=key)


def style_list():
    return "\n".join(f"  {k.ljust(10)}  {v['name']}" for k, v in STYLES.items())
