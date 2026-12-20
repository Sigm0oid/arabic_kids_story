#!/usr/bin/env python3
"""Personalized Arabic picture books (and little videos) for your kid.

  story.py list                                   themes, styles, places, characters, groups
  story.py new --theme sharing --with creche      write + draw + render a book (hero = default_kid)
  story.py new --theme brave --text-only          only the story.json (cheap); draw later with `illustrate`
  story.py illustrate books/<slug>                draw missing pages (skips the ones already there)
  story.py render books/<slug>                    rebuild book.html + book.pdf (after editing story.json)
  story.py redo books/<slug> --page 4             redraw one page (or --page cover) [--scene "..."]
  story.py video books/<slug> [--animate]         narrated video (Ken Burns; --animate = Veo clips, $$)
  story.py brief books/<slug>                     text brief for an image-capable agent (no API key)
  story.py push books/<slug>                      art (+pdf, video) -> GitHub release; art.json manifest stays in git
  story.py pull [books/<slug>]                    fetch + verify art from the release (after a fresh clone)
  story.py characters [--force]                   draw character sheets + compose the cast sheet
  story.py styles                                 draw one sample per style with the kid

--fake on any command = offline (sample story, placeholder art). --dry-run on `new` prints the
prompt and the list of image calls without calling anything.
"""

import argparse
import datetime as dt
import json
import shutil
import webbrowser
from pathlib import Path

from storybook import config as C
from storybook import fake, gemini, layout, prompts, refs


# ----------------------------------------------------------------------------- helpers


def _ext(cfg):
    return cfg.get("image_ext", "jpg")


def _style_for(cfg, story=None, override=None):
    return C.get_style(override or (story or {}).get("meta", {}).get("style") or cfg["style"])


def _load_book(path):
    book_dir = Path(path)
    return book_dir, C.load_json(book_dir / "story.json")


def _book_cast(fam, story):
    ids = [story["meta"]["kid"]] + list(story["meta"].get("with", []))
    for p in story["pages"]:
        ids += p.get("characters", [])
    return C.pick_characters(fam, list(dict.fromkeys(ids)))


def build_sheets(cfg, fam, chars, style, force=False, use_fake=False):
    """One image call per missing character sheet, then compose characters/cast_sheet_<style>.jpg for free."""
    for i, ch in enumerate(chars):
        out = C.sheet_path(style["id"], ch["id"])
        if out.exists() and not force:
            continue
        if use_fake:
            fake.placeholder(out, f"sheet {ch['id']}", i)
            continue
        refs_ = []
        sample = C.STYLES_DIR / f"{style['id']}.jpg"
        if sample.exists():
            refs_.append(("art style to match", sample))
        if ch.get("photo") and Path(ch["photo"]).exists():
            refs_.append(("photo for likeness", ch["photo"]))
        print(f"  character sheet: {ch['id']} ...")
        gemini.generate_image(cfg, prompts.character_sheet_prompt(style, ch), refs_=refs_, out_path=out)
    sheets = [C.sheet_path(style["id"], cid) for cid in fam["characters"]]
    if force or not C.cast_sheet(style["id"]):
        out = refs.compose_cast_sheet(sheets, C.CHARACTERS_DIR / f"cast_sheet_{style['id']}.jpg")
        if out:
            print(f"  cast sheet: {out}")


def illustrate(cfg, fam, story, book_dir, style, use_fake=False, only=None, dry_run=False):
    chars = fam["characters"]
    place = C.get_place(story["meta"].get("place", "home"))
    sheet = C.cast_sheet(style["id"])
    if not sheet and not use_fake and not dry_run:
        raise SystemExit(f"No characters/cast_sheet_{style['id']}.jpg. Run `story.py characters` first.")
    jobs = [("cover", story["cover_scene"], [story["meta"]["kid"]] + story["meta"].get("with", []), True)]
    jobs += [(f"page{p['n']:02d}", p["scene"], p["characters"], False) for p in story["pages"]]
    n_calls = 0
    for i, (name, scene, cids, is_cover) in enumerate(jobs):
        if only and name != only:
            continue
        out = book_dir / "pages" / f"{name}.{_ext(cfg)}"
        if layout.page_art(book_dir, name) and not only:
            continue
        page_chars = [chars[c] for c in cids if c in chars]
        prompt = prompts.page_prompt(style, scene, page_chars, place, cover=is_cover)
        n_calls += 1
        if dry_run:
            print(f"  [image call] {name}: 1 ref ({sheet.name if sheet else '-'}) + {len(prompt)} chars prompt")
            continue
        if use_fake:
            fake.placeholder(out, f"{name}: {scene}", i)
            continue
        print(f"  drawing {name} ...")
        gemini.generate_image(cfg, prompt, refs_=[("character sheet", sheet)], out_path=out)
    return n_calls


def render(cfg, fam, book_dir, story=None, pdf=None):
    """book.html (+ contact.jpg, index.html). pdf: None = config 'pdf' setting, True/False to force."""
    story = story or C.load_json(book_dir / "story.json")
    kid = fam["characters"][story["meta"]["kid"]]
    html_path = book_dir / "book.html"
    html_path.write_text(layout.build_html(cfg, story, book_dir, kid), encoding="utf-8")
    arts = [layout.page_art(book_dir, "cover")] + [layout.page_art(book_dir, f"page{p['n']:02d}") for p in story["pages"]]
    refs.contact_sheet([a for a in arts if a], book_dir / "contact.jpg")
    layout.write_index()
    print(f"HTML ready: {html_path}")
    if (book_dir / "pages").exists():
        from storybook import art

        art.write_manifest(book_dir)
    if cfg.get("pdf", True) if pdf is None else pdf:
        out = layout.book_pdf(cfg, story, book_dir, kid)
        print(f"PDF ready: {out}" if out else "PDF skipped: no Chrome found (set CHROME_BIN, or print book.html with Ctrl+P).")
    return html_path


# ----------------------------------------------------------------------------- commands


def cmd_list(_args):
    fam = C.load_family()
    print("themes:\n" + C.list_catalog("themes", "summary"))
    print("\nstyles:\n" + C.list_catalog("styles", "name"))
    print("\nplaces:\n" + C.list_catalog("places", "name_en"))
    print("\ncharacters:\n" + "\n".join(f"  {k.ljust(14)} {v['role']}" for k, v in fam["characters"].items()))
    print("\ngroups:\n" + "\n".join(f"  {k.ljust(14)} {', '.join(v)}" for k, v in fam["groups"].items()))


def cmd_new(args):
    cfg, fam = C.load_config(), C.load_family()
    kid_id = args.kid or fam.get("default_kid") or next(iter(fam["characters"]))
    kid = C.pick_characters(fam, [kid_id])[0]
    with_ids = [c for c in C.expand_ids(fam, [w.strip() for w in (args.with_ or "").split(",") if w.strip()]) if c != kid_id]
    chars = C.pick_characters(fam, [kid_id] + with_ids)
    theme, place, style = C.get_theme(args.theme), C.get_place(args.place), _style_for(cfg, override=args.style)
    C.check_place(chars, place, force=args.force)
    if args.pages:
        cfg["pages"] = args.pages

    slug = args.name or C.slugify(f"{kid_id}-{theme['id']}-{dt.date.today():%Y%m%d}")
    book_dir = C.BOOKS_DIR / slug
    if book_dir.exists() and not args.force and not args.dry_run:
        raise SystemExit(f"{book_dir} exists. Use --name for another slug or --force to overwrite.")

    print(f"[1/3] story: theme={theme['id']} place={place['id']} style={style['id']} pages={cfg['pages']} cast={[c['id'] for c in chars]}")
    if args.dry_run:
        print(prompts.story_prompt(cfg, kid, chars, theme, place, args.extra or ""))
        story = json.loads(json.dumps(fake.SAMPLE_STORY))
    elif args.story:
        story = C.load_json(args.story)
    elif args.fake:
        story = json.loads(json.dumps(fake.SAMPLE_STORY))
    else:
        story = gemini.write_story(cfg, kid, chars, theme, place, args.extra or "")
    closing = C.get_closing(theme["id"])
    if closing:
        story["closing"] = closing
    story["meta"] = {
        "kid": kid_id, "with": with_ids, "theme": theme["id"], "place": place["id"], "style": style["id"],
        "date": f"{dt.date.today():%Y-%m-%d}", "models": [cfg["text_model"], cfg["image_model"]],
    }
    if not args.dry_run:
        shutil.rmtree(book_dir, ignore_errors=True)
        C.save_json(book_dir / "story.json", story)
    print(f"      {story['title']}")
    for p in story["pages"]:
        print(f"      {p['n']:>2}. {p['text']}")

    if args.text_only and not args.dry_run:
        print(f"\nStory saved. Check/edit {book_dir / 'story.json'}, then `story.py illustrate {book_dir}`.")
        return
    print("[2/3] pictures ...")
    n = illustrate(cfg, fam, story, book_dir, style, use_fake=args.fake, dry_run=args.dry_run)
    if args.dry_run:
        print(f"\nDry run: 1 text call + {n} image calls, each with one {cfg['ref_px']}px reference image.")
        return
    print("[3/3] layout ...")
    out = render(cfg, fam, book_dir, story)
    print(f"\nDone. `story.py redo {book_dir} --page N` redraws a page; `story.py video {book_dir}` makes a video.")
    if not args.no_open:
        webbrowser.open(out.as_uri())


def cmd_illustrate(args):
    cfg, fam = C.load_config(), C.load_family()
    book_dir, story = _load_book(args.book)
    illustrate(cfg, fam, story, book_dir, _style_for(cfg, story), use_fake=args.fake)
    render(cfg, fam, book_dir, story)


def cmd_render(args):
    cfg, fam = C.load_config(), C.load_family()
    book_dir, story = _load_book(args.book)
    render(cfg, fam, book_dir, story, pdf=True if args.pdf else (False if args.no_pdf else None))


def cmd_redo(args):
    cfg, fam = C.load_config(), C.load_family()
    book_dir, story = _load_book(args.book)
    name = "cover" if args.page == "cover" else f"page{int(args.page):02d}"
    if args.scene:
        if name == "cover":
            story["cover_scene"] = args.scene
        else:
            story["pages"][int(args.page) - 1]["scene"] = args.scene
        C.save_json(book_dir / "story.json", story)
    for old in (book_dir / "pages").glob(f"{name}.*"):
        old.unlink()
    illustrate(cfg, fam, story, book_dir, _style_for(cfg, story), use_fake=args.fake, only=name)
    render(cfg, fam, book_dir, story)


def cmd_video(args):
    from storybook import video

    cfg = C.load_config()
    book_dir, story = _load_book(args.book)
    out = video.build(cfg, story, book_dir, voice=not args.no_voice, animate=args.animate, use_fake=args.fake,
                      music=args.music, style=_style_for(cfg, story))
    print(f"Video ready: {out}")


def cmd_brief(args):
    cfg, fam = C.load_config(), C.load_family()
    book_dir, story = _load_book(args.book)
    style = _style_for(cfg, story)
    print(prompts.brief(story, _book_cast(fam, story), style, C.get_place(story["meta"].get("place", "home")),
                        C.cast_sheet(style["id"]) or f"characters/cast_sheet_{style['id']}.jpg"))


def cmd_push(args):
    from storybook import art

    for b in args.books:
        art.push(Path(b), dry_run=args.dry_run)


def cmd_pull(args):
    from storybook import art

    cfg, fam = C.load_config(), C.load_family()
    books = [Path(b) for b in args.books] or sorted(d for d in C.BOOKS_DIR.iterdir() if (d / "art.json").exists())
    for b in books:
        art.pull(b, source=args.from_, force=args.force)
        if args.render:
            render(cfg, fam, b)


def cmd_characters(args):
    cfg, fam = C.load_config(), C.load_family()
    style = _style_for(cfg, override=args.style)
    build_sheets(cfg, fam, list(fam["characters"].values()), style, force=args.force, use_fake=args.fake)
    print(f"Sheets: characters/<id>/sheet_{style['id']}.jpg; reference used for every page: "
          f"{C.cast_sheet(style['id'])}. Not happy with one? Edit its `look` in family.json and rerun with --force.")


def cmd_styles(args):
    cfg, fam = C.load_config(), C.load_family()
    kid = C.pick_characters(fam, [args.kid or fam.get("default_kid") or next(iter(fam["characters"]))])[0]
    C.STYLES_DIR.mkdir(exist_ok=True)
    refs_ = [("photo for likeness", kid["photo"])] if kid.get("photo") and Path(kid["photo"]).exists() else []
    for i, (sid, st) in enumerate(C.catalog("styles").items()):
        out = C.STYLES_DIR / f"{sid}.jpg"
        if out.exists() and not args.force:
            continue
        if args.fake:
            fake.placeholder(out, f"style {sid}", i)
        else:
            print(f"  drawing {sid} ...")
            gemini.generate_image(cfg, prompts.style_sample_prompt(dict(st, id=sid), kid), refs_=refs_, out_path=out)
    refs.contact_sheet(sorted(C.STYLES_DIR.glob("*.jpg")), C.STYLES_DIR / "preview.jpg")
    print(f"Open {C.STYLES_DIR / 'preview.jpg'}, then put your pick in config.json -> \"style\" (or use `new --style`).")


# ----------------------------------------------------------------------------- main


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fake", action="store_true", help="offline: sample story + placeholder art")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="themes, styles, places, characters, groups").set_defaults(fn=cmd_list)

    s = sub.add_parser("new", help="write + draw + render a book")
    s.add_argument("--theme", required=True, help="theme id or free text")
    s.add_argument("--kid", help="hero id (default: family.json -> default_kid)")
    s.add_argument("--with", dest="with_", default="", help="character ids and/or group names, comma-separated")
    s.add_argument("--place", default="home", help="place id or free text")
    s.add_argument("--style", help="style id for this book (default: config.json)")
    s.add_argument("--pages", type=int)
    s.add_argument("--extra", help="wishes for the author")
    s.add_argument("--story", help="use this story.json instead of calling the model")
    s.add_argument("--name", help="folder name under books/")
    s.add_argument("--text-only", action="store_true", help="stop after story.json")
    s.add_argument("--dry-run", action="store_true", help="show prompt + planned calls, call nothing")
    s.add_argument("--force", action="store_true")
    s.add_argument("--no-open", action="store_true")
    s.set_defaults(fn=cmd_new)

    for name, fn, h in (("illustrate", cmd_illustrate, "draw missing pages"), ("render", cmd_render, "rebuild book.html (+ book.pdf)"),
                        ("brief", cmd_brief, "print an illustration brief")):
        s = sub.add_parser(name, help=h)
        s.add_argument("book")
        if name == "render":
            s.add_argument("--pdf", action="store_true", help="force the PDF step")
            s.add_argument("--no-pdf", action="store_true")
        s.set_defaults(fn=fn)

    s = sub.add_parser("redo", help="redraw one page")
    s.add_argument("book")
    s.add_argument("--page", required=True, help="page number or 'cover'")
    s.add_argument("--scene", help="replace the illustration brief first")
    s.set_defaults(fn=cmd_redo)

    s = sub.add_parser("video", help="narrated video from a book")
    s.add_argument("book")
    s.add_argument("--animate", action="store_true", help="Veo image-to-video per page (paid, cached)")
    s.add_argument("--no-voice", action="store_true", help="skip TTS narration")
    s.add_argument("--music", help="background music file, mixed quietly")
    s.set_defaults(fn=cmd_video)

    s = sub.add_parser("push", help="bundle a book's art (+pdf/video) into dist/ and publish it as a GitHub release")
    s.add_argument("books", nargs="+")
    s.add_argument("--dry-run", action="store_true", help="bundle only, print the gh command")
    s.set_defaults(fn=cmd_push)

    s = sub.add_parser("pull", help="download + verify a book's art from its release (all books if none given)")
    s.add_argument("books", nargs="*")
    s.add_argument("--from", dest="from_", help="local art.zip or https URL instead of the release")
    s.add_argument("--render", action="store_true", help="rebuild html/pdf after pulling")
    s.add_argument("--force", action="store_true")
    s.set_defaults(fn=cmd_pull)

    s = sub.add_parser("characters", help="draw character sheets + cast sheet")
    s.add_argument("--style")
    s.add_argument("--force", action="store_true")
    s.set_defaults(fn=cmd_characters)

    s = sub.add_parser("styles", help="one sample image per style")
    s.add_argument("--kid")
    s.add_argument("--force", action="store_true")
    s.set_defaults(fn=cmd_styles)

    args = ap.parse_args(argv)
    args.fn(args)


if __name__ == "__main__":
    main()
