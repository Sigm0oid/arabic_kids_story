"""Gemini API calls: story text, images (Nano Banana), narration (TTS) and optional clips (Veo).

Only this file talks to the network. Everything is lazy-imported so --fake runs without google-genai."""

import json
import os
import time
import wave
from pathlib import Path

from . import prompts, refs

_client = None


def client():
    global _client
    if _client is None:
        try:
            from google import genai  # pip install google-genai
        except ImportError as e:
            raise SystemExit("pip install google-genai") from e
        key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        if not key:
            raise SystemExit("Set GEMINI_API_KEY (https://aistudio.google.com/apikey).")
        _client = genai.Client(api_key=key)
    return _client


def _retry(fn, tries=4):
    delay = 3
    for i in range(tries):
        try:
            return fn()
        except Exception as e:  # noqa: BLE001 - 429/503 are common
            if i == tries - 1:
                raise
            print(f"    retry {i + 1}/{tries - 1}: {str(e)[:120]}")
            time.sleep(delay)
            delay *= 2


def _usage(resp):
    u = getattr(resp, "usage_metadata", None)
    if u:
        print(f"    tokens: in={u.prompt_token_count} out={u.candidates_token_count}")


# ----------------------------------------------------------------------------- text


def write_story(cfg, kid, chars, theme, place, extra=""):
    from google.genai import types

    prompt = prompts.story_prompt(cfg, kid, chars, theme, place, extra)

    def call():
        resp = client().models.generate_content(
            model=cfg["text_model"],
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=prompts.STORY_SCHEMA,
                temperature=1.0,
                # Flash thinks by default; a toddler story does not need it.
                thinking_config=types.ThinkingConfig(thinking_budget=0) if "flash" in cfg["text_model"] else None,
            ),
        )
        _usage(resp)
        return json.loads(resp.text)

    story = _retry(call)
    story["pages"] = story["pages"][: int(cfg["pages"])]
    for i, p in enumerate(story["pages"], 1):
        p["n"] = i
    return story


# ----------------------------------------------------------------------------- images


def generate_image(cfg, prompt, refs_=(), out_path=None, aspect="1:1"):
    """refs_: list of (label, image_path). Each reference is shrunk to cfg['ref_px'] before upload."""
    from google.genai import types

    contents = []
    for label, path in refs_:
        data, mime = refs.shrink(path, int(cfg.get("ref_px", 768)))
        contents.append(f"Reference - {label}:")
        contents.append(types.Part.from_bytes(data=data, mime_type=mime))
    contents.append(prompt)

    def call(with_aspect=True):
        kwargs = {"response_modalities": ["IMAGE"]}
        if with_aspect:
            kwargs["image_config"] = types.ImageConfig(aspect_ratio=aspect)
        resp = client().models.generate_content(
            model=cfg["image_model"], contents=contents, config=types.GenerateContentConfig(**kwargs)
        )
        _usage(resp)
        for part in resp.candidates[0].content.parts:
            if getattr(part, "inline_data", None) and part.inline_data.data:
                return part.inline_data.data
        raise RuntimeError("no image in response (safety block or empty answer)")

    try:
        data = _retry(call)
    except TypeError:  # older SDK without ImageConfig
        data = _retry(lambda: call(with_aspect=False))
    if out_path:
        refs.save_art(data, out_path)
    return data


# ----------------------------------------------------------------------------- audio


def narrate(cfg, text, out_wav, style_hint="Read slowly and warmly, like a bedtime story for a toddler."):
    """Arabic narration with Gemini TTS -> 24 kHz mono WAV."""
    from google.genai import types

    def call():
        resp = client().models.generate_content(
            model=cfg["tts_model"],
            contents=f"{style_hint}\n{text}",
            config=types.GenerateContentConfig(
                response_modalities=["AUDIO"],
                speech_config=types.SpeechConfig(
                    voice_config=types.VoiceConfig(
                        prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=cfg.get("tts_voice", "Kore"))
                    )
                ),
            ),
        )
        _usage(resp)
        return resp.candidates[0].content.parts[0].inline_data.data

    pcm = _retry(call)
    Path(out_wav).parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out_wav), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(24000)
        w.writeframes(pcm)
    return out_wav


# ----------------------------------------------------------------------------- video


def animate(cfg, image_path, prompt, out_mp4, seconds=6, aspect="16:9"):
    """Image-to-video with Veo (expensive: ~$0.10-0.40 per second of video). Returns out_mp4."""
    from google.genai import types

    data, mime = refs.shrink(image_path, 1280)
    op = client().models.generate_videos(
        model=cfg["video_model"],
        prompt=prompt,
        image=types.Image(image_bytes=data, mime_type=mime),
        config=types.GenerateVideosConfig(aspect_ratio=aspect, duration_seconds=seconds, number_of_videos=1),
    )
    while not op.done:
        time.sleep(8)
        op = client().operations.get(op)
    if getattr(op, "error", None):
        raise RuntimeError(f"Veo: {op.error}")
    vid = op.response.generated_videos[0]
    client().files.download(file=vid.video)
    Path(out_mp4).parent.mkdir(parents=True, exist_ok=True)
    vid.video.save(str(out_mp4))
    return out_mp4
