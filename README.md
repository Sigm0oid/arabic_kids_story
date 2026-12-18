# Arabic Kids Story

Personalized Arabic picture books for a small kid (ages 2-4). You describe your
family once (names, looks, favourite toy, teachers, friends), pick a drawing
style once, and then every book you make keeps the same characters and the same
look. Gemini writes the story in Modern Standard Arabic with full tashkeel,
Nano Banana (Gemini image model) draws the pictures, and you get a print-ready
square PDF (8.5 x 8.5 in + 0.125 in bleed, the standard Amazon KDP size).

Each book ends with a short, hand-checked closing quote (Quran verse or sahih
hadith) that matches the value of the story. The model never invents scripture;
it only gets the text from `storybook/closings.py`.

## What is in this repo

```
story.py                CLI (themes, styles, set-style, characters, new, render, redo)
storybook/
  themes.py             20 story themes: Arabic title, story arc, moral
  styles.py             5 drawing styles + the shared image rules (square, no text, calm bottom)
  closings.py           verified Quran / hadith closing quote per theme
  gemini.py             story prompt and image calls (reference images keep characters consistent)
  layout.py             RTL HTML/CSS page template and the PDF engines
  config.py             paths, config.json / family.json loading
  fake.py               offline mode (sample story + placeholder art) for layout testing
make_demo_books.py      the 10 hand-written demo stories below (writes books/NN-*/story.json)
make_briefs.py          builds one illustration brief per book (used to draw the demos)
assets/fonts/           Noto Naskh Arabic (body) and Noto Kufi Arabic (titles), OFL
styles/*.jpg            one sample per style, drawn with the kid, plus preview.jpg
characters/             character sheets (drawn once per style); family photos stay local
books/                  the finished books (see below)
config.json.example     style, page count, trim/bleed, model names
family.json.example     the cast: kid, parents, toy, teachers, friends
```

## The finished books

Ten watercolor books for Omar (3), set at the creche. Each one is 10 pages plus
a cover, a dedication page and a closing page. Every book folder has:

- `story.json` - title, dedication, moral, the Arabic text of every page, the
  English scene description used for the drawing, and which characters appear.
  Edit this freely, then run `./story.py render books/<slug>`.
- `pages/cover.jpg`, `pages/page01.jpg` ... `pages/page10.jpg` - the art, square 1:1.
- `book.html` - the RTL layout that gets printed.
- `book.pdf` - the print file.
- `brief.txt` - the exact illustration brief that was used.

| Book | Title | Value | Cast besides Omar + Spidey |
|---|---|---|---|
| `01-honesty` | عُمَرُ يَقُولُ الحَقِيقَةَ | telling the truth after spilling the paint | Mama, Baba, Laura |
| `02-sharing` | عُمَرُ يُشَارِكُ | sharing the blocks | Sarah, Phibi |
| `03-friendship` | ابْتِسَامَةُ عُمَرَ | a smile makes a new friend | Johanna, Romeo |
| `04-patience` | عُمَرُ يَنْتَظِرُ دَوْرَهُ | waiting for a turn on the slide | Laura, Romeo, Phibi |
| `05-thankful` | شُكْرًا يَا رَبِّ | noticing good things on a rainy day | Mama, Baba, Sarah |
| `06-cleanliness` | أَيْدِي عُمَرَ النَّظِيفَةُ | washing hands before lunch | Laura, Romeo |
| `07-forgiveness` | عُمَرُ يُسَامِحُ | forgiving a friend who knocked the castle | Johanna, Phibi |
| `08-helping` | عُمَرُ المُسَاعِدُ | even a small kid can help | Sarah, Romeo, Phibi |
| `09-gentleness` | عُمَرُ وَالأَرْنَبُ | being gentle with animals | Johanna, Romeo |
| `10-eating` | بِسْمِ اللهِ، هَيَّا نَأْكُلُ | lunch manners: bismillah, right hand | Laura, Phibi |

`books/omar-honesty-demo` is the very first prototype (same story as 01, older
layout). It is kept for comparison only.

How these ten were made: the stories were written by hand in
`make_demo_books.py` (so the Arabic could be checked line by line), the cast
sheet `characters/cast_sheet_watercolor.jpg` was drawn first, then every page
was drawn with that sheet as a reference image, using the brief in
`brief.txt`. The text and layout were then rendered with `./story.py render`.
A new book made with `./story.py new` follows the same pipeline automatically.

## Setup (once, on your laptop)

```bash
cd arabic_kids_story
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt            # google-genai, pillow, pypdf (+ weasyprint off-Mac)
export GEMINI_API_KEY=...                   # https://aistudio.google.com/apikey
cp config.json.example config.json
cp family.json.example family.json          # edit names, roles, descriptions, photos
```

PDFs are produced by Google Chrome in headless mode (found automatically on a
Mac; set `CHROME_BIN` elsewhere). Without Chrome it falls back to WeasyPrint.

`family.json` holds the cast. Each entry has an id (used on the command line),
`name_en`, `name_ar` (with tashkeel), `role`, `description_en` (what the
character looks like; this is what keeps them consistent) and optionally a
`photo`. Put photos in `characters/` (`omar.jpg`, `mama.jpg`, ...). Photos are
only used as a likeness reference for the drawn character and are sent to the
Gemini API; they are git-ignored and never leave your machine otherwise.
Characters without a photo (toys, teachers, friends) are drawn from
`description_en` alone.

## Pick the drawing style (once)

```bash
./story.py styles --kid omar      # draws the 5 styles with your kid, opens styles/preview.html
./story.py set-style watercolor   # watercolor | flat | 3d | clay | kawaii
./story.py characters             # character sheets for everyone, in that style
```

Look at `characters/<id>/sheet_<style>.png`. If someone does not look right,
tweak `description_en` and run `./story.py characters --force`. These sheets
are passed as reference images to every page call, which is what keeps the
characters the same across pages and across books.

## Make a book

```bash
./story.py themes
./story.py new --kid omar --with mama,baba,spidey,laura --theme first_day --place "the creche"
```

Output goes to `books/<kid>-<theme>-<date>/` with the same files as above.

Options: `--theme "any free-text idea"`, `--extra "mention his red bike"`,
`--name my-slug`, `--fake` (offline, placeholder art, to test the layout
without spending API calls).

Fix-ups:

```bash
./story.py render books/<slug>                     # after editing story.json text
./story.py redo books/<slug> --page 4              # redraw one page
./story.py redo books/<slug> --page cover --scene "Omar waving at the creche door, sunny"
```

To regenerate the ten demo `story.json` files (for example after editing the
Arabic in `make_demo_books.py`): `python3 make_demo_books.py books` then
`./story.py render books/<slug>`.

## Printing

- Home or print shop: print `book.pdf` at 100% on square or A4 paper. The trim
  line is 0.125 in inside the page edge; text sits inside the 0.375 in safe zone.
- Amazon KDP: the interior is already the right size. KDP needs at least 24
  pages, so raise `"pages"` in `config.json` (or add activity pages). The one
  missing piece is the full-wrap cover PDF (front + spine + back).

## Content rules baked in

- Modern Standard Arabic, full tashkeel, short sentences, lots of repetition
  and sound words, one idea per page.
- The toy is a comfort object: it never talks or moves on its own.
- Images are square, full-bleed, with no text or borders, and the bottom quarter
  is kept calm so the Arabic text can be printed over it.
- Closing quotes come only from `storybook/closings.py`.
