"""Optional: turn a book into a short narrated video (books/<slug>/video/<slug>.mp4).

Cheap by default: the existing page art + gentle Ken Burns zoom (ffmpeg) + Arabic captions (Pillow)
+ Gemini TTS narration (a few hundred tokens per page). `--animate` swaps the still for a Veo
image-to-video clip per page, which costs real money, so it is opt-in and cached per page.

Needs ffmpeg on PATH. Fonts: assets/fonts (Noto Naskh Arabic)."""

import shutil
import subprocess
import wave
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, features

from . import gemini, layout
from .config import ASSETS_DIR

W, H, FPS = 1920, 1080, 25
MIN_SEC, PAD_SEC = 4.0, 0.8


def _run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"ffmpeg failed:\n{' '.join(cmd)}\n{r.stderr[-1500:]}")


def _font(size):
    p = ASSETS_DIR / "fonts" / "NotoNaskhArabic-Bold.ttf"
    try:
        return ImageFont.truetype(str(p), size)
    except OSError:
        return ImageFont.load_default()


def frame(art_path, out_path):
    """Square art centred on a blurred, darkened copy of itself -> 1920x1080 JPEG."""
    art = Image.open(art_path).convert("RGB")
    bg = art.resize((W, W)).crop((0, (W - H) // 2, W, (W - H) // 2 + H)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.eval(bg, lambda v: int(v * 0.55))
    fg = art.resize((H, H))
    bg.paste(fg, ((W - H) // 2, 0))
    bg.save(out_path, "JPEG", quality=92)
    return out_path


def _wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = f"{cur} {w}".strip()
        if draw.textlength(t, font=font, direction="rtl") <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def caption(text, out_path, font_px=58):
    """Transparent 1920x1080 PNG with the Arabic text in a rounded box at the bottom."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if not text:
        img.save(out_path)
        return out_path
    if not features.check("raqm"):
        print("    (Pillow without raqm: Arabic captions would be unshaped, skipping captions)")
        img.save(out_path)
        return out_path
    d = ImageDraw.Draw(img)
    font = _font(font_px)
    lines = _wrap(d, text, font, W * 0.72)
    lh = int(font_px * 1.9)
    box_h = lh * len(lines) + 50
    x0, x1 = int(W * 0.12), int(W * 0.88)
    y1 = H - 48
    y0 = y1 - box_h
    d.rounded_rectangle((x0, y0, x1, y1), radius=36, fill=(255, 253, 247, 232))
    y = y0 + 25
    for ln in lines:
        d.text(((x0 + x1) // 2, y + lh // 2), ln, font=font, fill=(43, 33, 24, 255),
               anchor="mm", direction="rtl", language="ar")
        y += lh
    img.save(out_path)
    return out_path


def wav_seconds(path):
    with wave.open(str(path)) as w:
        return w.getnframes() / float(w.getframerate())


def clip(frame_jpg, caption_png, audio_wav, out_mp4, seconds, src_mp4=None):
    """One page: Ken Burns on the still (or a Veo clip) + caption overlay + narration/silence."""
    n = int(seconds * FPS)
    if src_mp4:
        vin = ["-stream_loop", "-1", "-i", str(src_mp4)]
        vf = f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}[v0];"
    else:
        vin = ["-loop", "1", "-framerate", str(FPS), "-i", str(frame_jpg)]
        # upscale first so the zoom does not jitter
        vf = (f"[0:v]scale=3840:-2,zoompan=z='1+0.08*on/{n}':d={n}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
              f":s={W}x{H}:fps={FPS}[v0];")
    ain = ["-i", str(audio_wav)] if audio_wav else ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono"]
    cmd = ["ffmpeg", "-y", *vin, "-i", str(caption_png), *ain,
           "-filter_complex", vf + "[v0][1:v]overlay=0:0:format=auto,format=yuv420p[v]",
           "-map", "[v]", "-map", "2:a", "-t", f"{seconds:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
           "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "1", "-shortest", str(out_mp4)]
    _run(cmd)
    return out_mp4


def concat(clips, out_mp4, music=None, music_gain=0.12):
    lst = Path(out_mp4).with_suffix(".txt")
    lst.write_text("".join(f"file '{Path(c).resolve()}'\n" for c in clips), encoding="utf-8")
    if music:
        cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-stream_loop", "-1", "-i", str(music),
               "-filter_complex", f"[1:a]volume={music_gain}[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=2[a]",
               "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", str(out_mp4)]
    else:
        cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(out_mp4)]
    _run(cmd)
    lst.unlink(missing_ok=True)
    return out_mp4


def build(cfg, story, book_dir, voice=True, animate=False, use_fake=False, music=None, style=None):
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg not found. macOS: brew install ffmpeg")
    book_dir = Path(book_dir)
    vdir = book_dir / "video"
    vdir.mkdir(exist_ok=True)
    items = [("cover", story["title"], story["cover_scene"])]
    items += [(f"page{p['n']:02d}", p["text"], p["scene"]) for p in story["pages"]]
    items.append(("end", story.get("moral", ""), ""))
    clips = []
    for name, text, scene in items:
        art = layout.page_art(book_dir, "cover" if name == "end" else name)
        if not art:
            print(f"  {name}: no art yet, skipping")
            continue
        f_jpg = vdir / f"{name}.jpg"
        c_png = vdir / f"{name}_caption.png"
        a_wav = vdir / f"{name}.wav"
        v_mp4 = vdir / f"{name}_veo.mp4"
        out = vdir / f"{name}_clip.mp4"
        if not f_jpg.exists():
            frame(art, f_jpg)
        caption(text, c_png)
        if voice and text and not use_fake and not a_wav.exists():
            print(f"  narrating {name} ...")
            gemini.narrate(cfg, text, a_wav)
        audio = a_wav if a_wav.exists() else None
        seconds = max(MIN_SEC, wav_seconds(audio) + PAD_SEC) if audio else MIN_SEC
        src = None
        if animate and name != "end" and not use_fake:
            if not v_mp4.exists():
                print(f"  animating {name} with {cfg['video_model']} ...")
                look = (style or {}).get("prompt", "")
                gemini.animate(cfg, f_jpg, f"{look} Gentle, slow, subtle motion of this exact scene: {scene}. "
                               "Characters keep the same look. Calm camera, no new elements, no text.", v_mp4,
                               seconds=8 if seconds > 6 else 6)
            src = v_mp4
        print(f"  clip {name} ({seconds:.1f}s)")
        clip(f_jpg, c_png, audio, out, seconds, src_mp4=src)
        clips.append(out)
    final = vdir / f"{book_dir.name}.mp4"
    concat(clips, final, music=music)
    for c in clips:
        c.unlink(missing_ok=True)
    return final
