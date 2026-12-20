# Arabic Kids Story

Personalized Arabic picture books (ages 2-4) for your kid, plus an optional
little narrated video. Describe the cast once, pick a style once, and every new
book reuses the same characters, places and look.

Gemini writes the story (Modern Standard Arabic, full tashkeel), Nano Banana
draws it, the output is `book.html` plus `book.pdf` (print-ready 8.5 x 8.5 in +
bleed, made by headless Chrome; if Chrome is not found the PDF is skipped and
Ctrl/Cmd+P on book.html gives the same file). Each book ends with a hand-checked Quran/hadith quote from
`data/closings.json`; the model never writes scripture.

## Layout

```
story.py              CLI
storybook/config.py   paths + loaders for config.json, family.json, data/*.json
storybook/prompts.py  every prompt (story, page, character sheet, brief)
storybook/gemini.py   API calls: text, image, TTS, Veo (the only file that talks to the network)
storybook/refs.py     shrink reference images, save WebP/JPEG, compose cast/contact sheets
storybook/layout.py   book.html viewer + print CSS, books/index.html, PDF via headless Chrome
storybook/art.py      art manifests + GitHub Releases (push / pull)
storybook/video.py    optional video: Ken Burns + captions + narration (+ Veo with --animate)
storybook/fake.py     offline mode
data/themes.json      20 themes (summary, arc, moral)      data/places.json   reusable settings
data/styles.json      6 styles (watercolor, flat, pixar, clay, kawaii, lego)   data/closings.json
family.json           your cast + groups + rules (copy from family.json.example)
characters/           cast_sheet_<style>.jpg = the one reference image sent with every page
books/<slug>/         story.json + art.json in git; pages/*.webp, book.html, book.pdf, contact.jpg are built/pulled
.github/workflows/    CI: pulls art from releases, renders html + pdf, publishes GitHub Pages
```

## Where things are stored (why the repo is small)

Git keeps only what is irreplaceable and small: code, the JSON catalogs, every
book's `story.json` (the Arabic text and scene briefs) and `art.json` (sha256
of each page), plus the cast sheets. That is a few MB and grows ~10 KB per book.

The pictures live in one GitHub Release per book (tag `book-<slug>`, asset
`art.zip`, plus `book.pdf` and the video when you have them):

```bash
./story.py push books/11-pasta          # zip pages -> dist/releases/<slug>/ and `gh release create`
./story.py pull                         # after a fresh clone: download + verify every book's art
./story.py pull books/11-pasta --render # one book, then rebuild html + pdf
```

`pull` also accepts `--from some/art.zip` or an https URL. The GitHub Action
(`build-books.yml`) does `pull --render` for every book on each push, uploads
the PDFs to the releases and publishes `books/` as a GitHub Pages site, so you
never need Chrome locally. Enable it once in repo Settings -> Pages -> Source:
GitHub Actions.

Add your own theme/place/style by adding a key to the JSON (or to
`data/<name>.local.json`, which is git-ignored and merged on top). Add a
character by adding it to `family.json`; its `look` is what the artist sees.
A character can carry rules: `never_places` / `only_places` (place ids) make
`new` refuse an impossible cast (e.g. Rayan and Malek never go to the creche),
and `note` is passed to the author as a story rule.

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt          # google-genai, pillow
export GEMINI_API_KEY=...                # https://aistudio.google.com/apikey
cp config.json.example config.json
cp family.json.example family.json       # edit names, looks, photos
brew install ffmpeg                      # only for `video`
```

## Use

```bash
./story.py list                                       # what is available
./story.py characters                                 # sheets + characters/cast_sheet_watercolor.jpg (once per style)
./story.py new --theme sharing --with creche          # hero = default_kid; groups or ids in --with
./story.py new --theme brave --place park --style pixar --text-only   # story only, read it first
./story.py illustrate books/<slug>                    # then draw it
./story.py redo books/<slug> --page 4 --scene "..."   # fix one picture
./story.py render books/<slug>                        # after editing the Arabic in story.json (html + pdf)
./story.py video books/<slug>                         # narrated slideshow; add --animate for Veo clips
./story.py brief books/<slug>                         # brief for an image-capable agent, no API key needed
```

`--fake` runs anything offline with placeholder art. `new --dry-run` prints the
story prompt and the list of image calls without calling anything.

## Keeping it cheap

- Default text model is `gemini-2.5-flash` with thinking off; the whole story
  prompt is ~600 tokens and the answer ~1500.
- Every page call sends exactly one reference image (the cast sheet), shrunk
  to 768 px, so it costs one 258-token tile instead of 4+ images x 4 tiles.
- `new --text-only` lets you read and fix the story before paying for 11
  pictures; `illustrate` and `redo` only draw what is missing.
- Art is stored as WebP (q82, ~180 KB a page) outside git, and the video is built from the
  pages you already have (TTS is a few hundred tokens per page; Veo is opt-in).

## Books so far

Ten watercolor books for Omar at the creche (`books/01-honesty` ...
`books/10-eating`), then three with Uncle Hamdi and the older friends Rayan
and Malek at home and at the play area (`11-pasta`, `12-big-slide`,
`13-blanket-fort`). Open `books/index.html`.
