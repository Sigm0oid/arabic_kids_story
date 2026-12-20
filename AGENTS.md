# Notes for coding agents

Read this instead of the whole repo.

- One CLI: `./story.py` (see its docstring). All data is JSON: `family.json`
  (cast, groups, default_kid), `data/themes.json`, `data/places.json`,
  `data/styles.json`, `data/closings.json`. Prefer editing JSON over Python.
- To make a book: `./story.py new --theme <id|free text> --with <ids|groups>
  --place <id|free text> [--style <id>] [--text-only]`. Output:
  `books/<slug>/{story.json,pages/*.jpg,book.html,contact.jpg}`.
- Git holds only `story.json` + `art.json` per book (plus code, data, cast sheets).
  Pictures come from GitHub Releases: run `./story.py pull` after cloning; after
  drawing or redoing pages run `./story.py push books/<slug>`. Never commit
  `pages/`, PDFs or videos.
- To check a book visually, open `books/<slug>/contact.jpg` (one grid image)
  rather than 11 page files.
- To draw pages without the Gemini API (e.g. with your own image tool):
  `./story.py brief books/<slug>` prints the brief; save images as
  `books/<slug>/pages/cover.jpg`, `page01.jpg` ...; then `./story.py render`.
- The single reference image for a style is `characters/cast_sheet_<style>.jpg`.
  New character or new look: edit `family.json`, run `./story.py characters --force`.
- Cast rules live in `family.json`: `never_places` / `only_places` are enforced by
  `new` (Rayan and Malek: never the creche; they visit home, park, playground),
  `note` goes into the story prompt. Respect them when hand-writing stories too.
- `--fake` works offline for every command; `new --dry-run` shows prompts and
  the number of calls. Keep prompts in `storybook/prompts.py` short.
- Photos in `characters/*.jpg` are private and git-ignored. Never commit them.
