#!/usr/bin/env python3
"""Personalized Arabic picture books for your kid.

  story.py themes                               list story themes
  story.py styles --kid omar                    draw 5 style samples of your kid, open styles/preview.html
  story.py set-style watercolor                 choose the style once; it is reused for every book
  story.py characters [--force]                 draw a character sheet for everyone in family.json
  story.py new --kid omar --with mama,baba,spiderman,laura --theme first_day --place "the creche"
  story.py render books/<slug>                  rebuild HTML + PDF after editing story.json
  story.py redo books/<slug> --page 4           regenerate one illustration (or --page cover)

Add --fake to any command to run offline with placeholder art (layout testing).
"""

import argparse
import datetime as dt
import json
import shutil
import sys
import webbrowser
from pathlib import Path

from storybook import config as C
from storybook import fake, gemini, layout
from storybook.closings import get_closing
from storybook.styles import STYLES, get_style, style_list
from storybook.themes import THEMES, get_theme, theme_list


def _style_ref(cfg):
    if not cfg.get("style"):
        raise SystemExit("No style chosen yet. Run `story.py styles --kid <id>` then `story.py set-style <id>`.")
    style = get_style(cfg["style"])
    for ext in ("png", "jpg", "jpeg"):
        ref = C.STYLES_DIR / f"{style['id']}.{ext}"
        if ref.exists():
            return style, ref
    return style, None


def _sheet_path(cfg, char):
    return C.CHARACTERS_DIR / char["id"] / f"sheet_{cfg['style']}.png"


# ----------------------------------------------------------------------------- commands


def cmd_themes(_args):
    print(theme_list())


def cmd_styles(args):
    cfg, fam = C.load_config(), C.load_family()
    kid = C.pick_characters(fam, [args.kid])[0]
    C.STYLES_DIR.mkdir(exist_ok=True)
    scene = (
        f"{kid['name_en']}, a {kid.get('gender', 'child')} aged {kid.get('age', 3)}, {kid.get('description_en', '')} "
        "sitting on a sunny rug, laughing, building a tower of colourful blocks, a toy next to them. "
        "Children's picture book page. No text."
    )
    refs = [("photo of the child for likeness", kid["photo"])] if kid.get("photo") and not args.fake else []
    tiles = []
    for i, (sid, st) in enumerate(STYLES.items()):
        out = C.STYLES_DIR / f"{sid}.png"
        if out.exists() and not args.force:
            print(f"  {sid}: exists, skipping (use --force)")
        elif args.fake:
            fake.placeholder(out, f"style {sid}", i)
        else:
            print(f"  drawing {sid} ...")
            gemini.generate_image(cfg, f"{st['prompt']}\n\n{scene}", refs=refs, out_path=out)
        tiles.append(f"<figure><img src='{out.name}'><figcaption><b>{sid}</b> - {st['name']}</figcaption></figure>")
    preview = C.STYLES_DIR / "preview.html"
    preview.write_text(
        "<html><body style='font-family:sans-serif;background:#222;color:#eee'><h2>Pick a style, then run: "
        "story.py set-style &lt;id&gt;</h2><div style='display:grid;grid-template-columns:repeat(3,1fr);gap:16px'>"
        + "".join(tiles) + "</div><style>img{width:100%;border-radius:12px}</style></body></html>",
        encoding="utf-8",
    )
    print(f"Open {preview}")
    if not args.no_open:
        webbrowser.open(preview.as_uri())


def cmd_set_style(args):
    get_style(args.style)
    cfg = C.load_config()
    cfg["style"] = args.style
    C.save_config(cfg)
    print(f"Style set to {args.style}. Character sheets will be (re)drawn in this style on next use.")


def build_sheets(cfg, chars, force=False, use_fake=False):
    style, style_ref = _style_ref(cfg)
    for i, ch in enumerate(chars):
        out = _sheet_path(cfg, ch)
        if out.exists() and not force:
            continue
        if use_fake:
            fake.placeholder(out, f"sheet {ch['id']}", i)
            continue
        refs = []
        if style_ref:
            refs.append(("art style to match", style_ref))
        if ch.get("photo"):
            if not Path(ch["photo"]).exists():
                raise SystemExit(f"Photo not found for {ch['id']}: {ch['photo']}")
            refs.append(("photo for likeness", ch["photo"]))
        print(f"  character sheet: {ch['id']} ...")
        gemini.generate_image(cfg, gemini.character_sheet_prompt(style, ch), refs=refs, out_path=out)


def cmd_characters(args):
    cfg, fam = C.load_config(), C.load_family()
    build_sheets(cfg, list(fam["characters"].values()), force=args.force, use_fake=args.fake)
    print(f"Sheets in {C.CHARACTERS_DIR}/<id>/sheet_{cfg['style']}.png - check them, --force to redraw.")


def illustrate(cfg, fam, story, book_dir, use_fake=False, only=None):
    style, style_ref = _style_ref(cfg)
    chars = fam["characters"]
    jobs = [("cover", story["cover_scene"], [cid for cid in [story["meta"]["kid"]] + story["meta"]["with"]])]
    for p in story["pages"]:
        jobs.append((f"page{p['n']:02d}", p["scene"], p["characters"]))
    for i, (name, scene, cids) in enumerate(jobs):
        if only and name != only:
            continue
        out = book_dir / "pages" / f"{name}.png"
        if out.exists() and not only:
            continue
        if use_fake:
            fake.placeholder(out, f"{name}: {scene}", i)
            continue
        page_chars = [chars[c] for c in cids if c in chars]
        refs = [("art style to match", style_ref)] if style_ref else []
        for ch in page_chars:
            sp = _sheet_path(cfg, ch)
            if sp.exists():
                refs.append((f"character sheet of {ch['name_en']} ({ch['role']})", sp))
        print(f"  illustrating {name} ...")
        gemini.generate_image(cfg, gemini.page_prompt(style, scene, page_chars), refs=refs, out_path=out)


def render(cfg, fam, book_dir):
    story = C.load_json(book_dir / "story.json")
    kid = fam["characters"][story["meta"]["kid"]]
    html_path = book_dir / "book.html"
    html_path.write_text(layout.build_html(cfg, story, book_dir, kid), encoding="utf-8")
    pdf_path = book_dir / "book.pdf"
    engine = layout.html_to_pdf(html_path, pdf_path)
    print(f"PDF ready ({engine}): {pdf_path}")
    return pdf_path


def cmd_new(args):
    cfg, fam = C.load_config(), C.load_family()
    kid = C.pick_characters(fam, [args.kid])[0]
    with_ids = [w.strip() for w in (args.with_ or "").split(",") if w.strip()]
    chars = C.pick_characters(fam, [args.kid] + with_ids)
    theme = get_theme(args.theme)
    style, _ = _style_ref(cfg)

    slug = args.name or C.slugify(f"{kid['id']}-{theme['id']}-{dt.date.today():%Y%m%d}")
    book_dir = C.BOOKS_DIR / slug
    if book_dir.exists() and not args.force:
        raise SystemExit(f"{book_dir} exists. Use --name for a new slug or --force to overwrite.")
    shutil.rmtree(book_dir, ignore_errors=True)
    book_dir.mkdir(parents=True)

    print(f"[1/4] writing the story ({theme['id']}, {cfg['pages']} pages, style {style['id']}) ...")
    if args.fake:
        story = json.loads(json.dumps(fake.SAMPLE_STORY))
    else:
        story = gemini.write_story(cfg, kid, chars, theme, args.place, args.extra or "")
    closing = get_closing(theme["id"])
    if closing:
        story["closing"] = closing
    story["meta"] = {
        "kid": kid["id"], "with": with_ids, "theme": theme["id"], "place": args.place,
        "style": style["id"], "date": f"{dt.date.today():%Y-%m-%d}", "models": [cfg["text_model"], cfg["image_model"]],
    }
    C.save_json(book_dir / "story.json", story)
    print(f"      title: {story['title']}")
    for p in story["pages"]:
        print(f"      {p['n']:>2}. {p['text']}")

    print("[2/4] character sheets ...")
    build_sheets(cfg, chars, use_fake=args.fake)
    print("[3/4] illustrations ...")
    illustrate(cfg, fam, story, book_dir, use_fake=args.fake)
    print("[4/4] layout + PDF ...")
    pdf = render(cfg, fam, book_dir)
    print(f"\nDone. Edit {book_dir / 'story.json'} and run `story.py render {book_dir}` to tweak text;"
          f" `story.py redo {book_dir} --page N` to redraw a page.")
    if not args.no_open:
        webbrowser.open(pdf.as_uri())


def cmd_render(args):
    render(C.load_config(), C.load_family(), Path(args.book))


def cmd_redo(args):
    cfg, fam = C.load_config(), C.load_family()
    book_dir = Path(args.book)
    story = C.load_json(book_dir / "story.json")
    name = "cover" if args.page == "cover" else f"page{int(args.page):02d}"
    if args.scene:
        if name == "cover":
            story["cover_scene"] = args.scene
        else:
            story["pages"][int(args.page) - 1]["scene"] = args.scene
        C.save_json(book_dir / "story.json", story)
    illustrate(cfg, fam, story, book_dir, use_fake=args.fake, only=name)
    render(cfg, fam, book_dir)


# ----------------------------------------------------------------------------- main


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fake", action="store_true", help="offline mode: sample story + placeholder art")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("themes", help="list story themes").set_defaults(fn=cmd_themes)

    s = sub.add_parser("styles", help="draw the 5 style samples with your kid")
    s.add_argument("--kid", required=True)
    s.add_argument("--force", action="store_true")
    s.add_argument("--no-open", action="store_true")
    s.set_defaults(fn=cmd_styles)

    s = sub.add_parser("set-style", help="choose the style for all future books: " + ", ".join(STYLES))
    s.add_argument("style")
    s.set_defaults(fn=cmd_set_style)

    s = sub.add_parser("characters", help="draw/refresh character sheets in the chosen style")
    s.add_argument("--force", action="store_true")
    s.set_defaults(fn=cmd_characters)

    s = sub.add_parser("new", help="write + illustrate + print a new book")
    s.add_argument("--kid", required=True, help="character id of the hero (from family.json)")
    s.add_argument("--with", dest="with_", default="", help="comma-separated character ids")
    s.add_argument("--theme", required=True, help="theme id (see `themes`) or free text")
    s.add_argument("--place", default="home", help='setting, e.g. "the creche", "the park", "grandma\'s house"')
    s.add_argument("--extra", help="extra wishes for the author (free text)")
    s.add_argument("--name", help="folder name under books/")
    s.add_argument("--force", action="store_true")
    s.add_argument("--no-open", action="store_true")
    s.set_defaults(fn=cmd_new)

    s = sub.add_parser("render", help="rebuild HTML + PDF of an existing book")
    s.add_argument("book")
    s.set_defaults(fn=cmd_render)

    s = sub.add_parser("redo", help="regenerate one illustration")
    s.add_argument("book")
    s.add_argument("--page", required=True, help="page number or 'cover'")
    s.add_argument("--scene", help="replace the illustration brief first")
    s.set_defaults(fn=cmd_redo)

    args = ap.parse_args(argv)
    args.fn(args)


if __name__ == "__main__":
    main()
