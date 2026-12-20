"""Art lives outside git. Each book keeps a tiny `art.json` manifest in the repo; the pixels live in a
GitHub Release (one per book, tag `book-<slug>`) or any URL / local zip.

  story.py push books/<slug>   zip pages/ (+ book.pdf, video) -> dist/releases/<slug>/ and `gh release create`
  story.py pull books/<slug>   download art.zip from the manifest's release (or --from file/url) and verify sha256

Needs the GitHub CLI (`gh`) for push and for pulling from private repos; public releases pull with plain HTTPS."""

import hashlib
import json
import shutil
import subprocess
import urllib.request
import zipfile
from pathlib import Path

from .config import ROOT, load_json, save_json

DIST = ROOT / "dist" / "releases"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def repo_slug():
    """owner/repo from config or from the git remote."""
    cfg = load_json(ROOT / "config.json", default={})
    if cfg.get("github_repo"):
        return cfg["github_repo"]
    try:
        url = subprocess.run(["git", "-C", str(ROOT), "remote", "get-url", "origin"], capture_output=True, text=True, check=True).stdout.strip()
        return url.rstrip("/").removesuffix(".git").split("github.com")[-1].lstrip(":/")
    except Exception:  # noqa: BLE001
        return None


def write_manifest(book_dir):
    book_dir = Path(book_dir)
    pages = sorted((book_dir / "pages").glob("*.*"))
    man = {
        "release": f"book-{book_dir.name}",
        "asset": "art.zip",
        "repo": repo_slug(),
        "files": {p.name: sha256(p) for p in pages},
    }
    save_json(book_dir / "art.json", man)
    return man


def verify(book_dir, man=None):
    book_dir = Path(book_dir)
    man = man or load_json(book_dir / "art.json")
    missing = [n for n, h in man["files"].items() if not (book_dir / "pages" / n).exists()]
    bad = [n for n, h in man["files"].items() if n not in missing and sha256(book_dir / "pages" / n) != h]
    return missing, bad


def push(book_dir, dry_run=False):
    """Bundle art (+ pdf, video) into dist/releases/<slug>/ and publish as a GitHub release."""
    book_dir = Path(book_dir)
    man = write_manifest(book_dir)
    out = DIST / book_dir.name
    out.mkdir(parents=True, exist_ok=True)
    art_zip = out / "art.zip"
    with zipfile.ZipFile(art_zip, "w", zipfile.ZIP_STORED) as z:  # webp/jpg do not compress further
        for name in man["files"]:
            z.write(book_dir / "pages" / name, f"pages/{name}")
    assets = [art_zip]
    for extra in (book_dir / "book.pdf", book_dir / "video" / f"{book_dir.name}.mp4"):
        if extra.exists():
            shutil.copy(extra, out / extra.name)
            assets.append(out / extra.name)
    story = load_json(book_dir / "story.json")
    print(f"  bundled {len(man['files'])} pages -> {art_zip} ({art_zip.stat().st_size // 1024} KB)")
    if dry_run or not shutil.which("gh"):
        print("  gh not found or --dry-run: upload later with\n    "
              f"gh release create {man['release']} {' '.join(str(a) for a in assets)} --title \"{story['title']}\" --notes \"{book_dir.name}\"")
        return out
    cmd = ["gh", "release", "create", man["release"], *map(str, assets), "--title", story["title"], "--notes", book_dir.name]
    if man["repo"]:
        cmd += ["--repo", man["repo"]]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode and "already exists" in r.stderr:
        cmd = ["gh", "release", "upload", man["release"], *map(str, assets), "--clobber"] + (["--repo", man["repo"]] if man["repo"] else [])
        r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr)
    print(f"  released {man['release']}")
    return out


def pull(book_dir, source=None, force=False):
    """Fetch art for a book. source: local zip path, https URL, or None = the manifest's GitHub release."""
    book_dir = Path(book_dir)
    man = load_json(book_dir / "art.json")
    missing, bad = verify(book_dir, man)
    if not missing and not bad and not force:
        print(f"  {book_dir.name}: art already complete and verified")
        return
    tmp = book_dir / "_art.zip"
    if source and Path(source).exists():
        shutil.copy(source, tmp)
    elif source and source.startswith("http"):
        urllib.request.urlretrieve(source, tmp)
    elif (DIST / book_dir.name / "art.zip").exists():
        shutil.copy(DIST / book_dir.name / "art.zip", tmp)
    elif shutil.which("gh"):
        cmd = ["gh", "release", "download", man["release"], "--pattern", man["asset"], "--output", str(tmp), "--clobber"]
        if man.get("repo"):
            cmd += ["--repo", man["repo"]]
        subprocess.run(cmd, check=True)
    elif man.get("repo"):
        urllib.request.urlretrieve(f"https://github.com/{man['repo']}/releases/download/{man['release']}/{man['asset']}", tmp)
    else:
        raise SystemExit("No source: pass --from <zip|url>, install gh, or set github_repo in config.json")
    with zipfile.ZipFile(tmp) as z:
        z.extractall(book_dir)
    tmp.unlink()
    missing, bad = verify(book_dir, man)
    if missing or bad:
        raise SystemExit(f"  {book_dir.name}: verification failed. missing={missing} bad={bad}")
    print(f"  {book_dir.name}: {len(man['files'])} pages pulled and verified")
