"""Offline stand-ins used with --fake: a sample story and placeholder art. Lets you test the layout
and the PDF pipeline without an API key or network."""

from PIL import Image, ImageDraw

SAMPLE_STORY = {
    "title": "عُمَرُ فِي الرَّوْضَةِ",
    "dedication": "إِلَى عُمَرَ الحَبِيبِ، مِنْ مَامَا وَبَابَا.",
    "cover_scene": "Omar smiling at the creche door holding his Spidey the dinosaur plush, sunny morning.",
    "moral": "مَامَا وَبَابَا يَعُودَانِ دَائِمًا.",
    "pages": [
        {"n": 1, "text": "فِي الصَّبَاحِ، اسْتَيْقَظَ عُمَرُ وَقَالَ: اليَوْمَ يَوْمٌ جَدِيدٌ!", "scene": "Omar in bed stretching, morning light, Spidey the dinosaur plush on the pillow.", "characters": ["omar", "spidey"]},
        {"n": 2, "text": "لَبِسَ عُمَرُ حِذَاءَهُ، وَحَمَلَ صَدِيقَهُ سْبَايْدِي.", "scene": "Omar putting on shoes, hugging the Spidey the dinosaur plush, mama kneeling to help.", "characters": ["omar", "mama", "spidey"]},
        {"n": 3, "text": "وَصَلُوا إِلَى الرَّوْضَةِ. البَابُ كَبِيرٌ، وَعُمَرُ صَغِيرٌ.", "scene": "Wide shot of the creche entrance, Omar between mama and baba, holding hands.", "characters": ["omar", "mama", "baba"]},
        {"n": 4, "text": "قَالَ بَابَا: سَنَعُودُ بَعْدَ اللَّعِبِ. قَالَتْ مَامَا: نُحِبُّكَ.", "scene": "Close-up: baba crouching to Omar's level, mama kissing his head.", "characters": ["omar", "mama", "baba"]},
        {"n": 5, "text": "خَرَجَتِ المُعَلِّمَةُ لُورَا وَقَالَتْ: أَهْلًا يَا عُمَرُ!", "scene": "Teacher Laura at the door with open arms, bright classroom behind her.", "characters": ["omar", "laura"]},
        {"n": 6, "text": "شَعَرَ عُمَرُ بِالخَوْفِ قَلِيلًا، فَضَمَّ سْبَايْدِي.", "scene": "Omar hugging the toy tightly, big eyes, Laura smiling gently.", "characters": ["omar", "laura", "spidey"]},
        {"n": 7, "text": "فِي الرَّوْضَةِ أَلْوَانٌ وَمُكَعَّبَاتٌ وَأَصْدِقَاءُ كَثِيرُونَ.", "scene": "Omar discovering the play corner: blocks, paints, kids playing.", "characters": ["omar"]},
        {"n": 8, "text": "لَعِبَ عُمَرُ وَرَسَمَ وَغَنَّى مَعَ لُورَا.", "scene": "Omar painting at a small table, Laura singing, paint on his cheek.", "characters": ["omar", "laura"]},
        {"n": 9, "text": "وَعِنْدَ البَابِ... مَامَا وَبَابَا! عَادَا كَمَا وَعَدَا.", "scene": "Omar running to mama and baba at the door, arms wide, afternoon light.", "characters": ["omar", "mama", "baba"]},
        {"n": 10, "text": "قَالَ عُمَرُ: غَدًا أَعُودُ إِلَى الرَّوْضَةِ! الحَمْدُ لِلّٰهِ.", "scene": "Family walking home, Omar on baba's shoulders holding Spidey up high.", "characters": ["omar", "mama", "baba", "spidey"]},
    ],
}

PALETTE = ["#f6c7b6", "#bfe3d0", "#f9e79f", "#c9d6f2", "#f5b7d8", "#d7ccc8", "#b2ebf2", "#ffe0b2", "#dcedc8", "#e1bee7", "#ffccbc"]


def placeholder(out_path, label, idx=0, size=1024):
    img = Image.new("RGB", (size, size), PALETTE[idx % len(PALETTE)])
    d = ImageDraw.Draw(img)
    d.ellipse((size * 0.3, size * 0.15, size * 0.7, size * 0.55), fill="#ffffff", outline="#555555", width=6)
    d.rectangle((0, size * 0.75, size, size), fill=(255, 255, 255))
    d.text((40, 40), label, fill="#333333")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, quality=80) if str(out_path).endswith(".jpg") else img.save(out_path)
    return out_path
