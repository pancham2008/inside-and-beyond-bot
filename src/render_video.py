"""Render 38-45s Glowing 3D Science Short with YouTube Audio Library bgm/ auto-picker + sci-fi synth pad fallback."""

from __future__ import annotations

import json
import random
import subprocess
import tempfile
import wave
from pathlib import Path
from typing import Any

import numpy as np

from src.utils import atomic_write_json, get_logger

logger = get_logger("science_render")
SUPPORTED_BGM_EXTS = {".mp3", ".wav", ".m4a", ".ogg", ".flac"}


def pick_bgm_track(bgm_dir: Path) -> Path | None:
    if not bgm_dir.exists() or not bgm_dir.is_dir():
        return None
    candidates = [
        p for p in sorted(bgm_dir.iterdir())
        if p.is_file() and p.suffix.lower() in SUPPORTED_BGM_EXTS and p.stat().st_size > 4096
    ]
    if not candidates:
        return None
    chosen = random.choice(candidates)
    logger.info("Picked science bgm/ track: %s (from %d available)", chosen.name, len(candidates))
    return chosen


def _probe_audio_duration(audio_path: Path) -> float:
    try:
        out = subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(audio_path)],
            text=True,
        ).strip()
        return max(0.0, float(out))
    except Exception:
        return 0.0


def build_scifi_ambient_pad(duration: float, out_wav: Path, sr: int = 22050) -> Path:
    """Clean futuristic cosmic ambient synth pad (100% original copyright-free fallback)."""
    n = int((duration + 1.2) * sr)
    t = np.linspace(0.0, n / float(sr), n, endpoint=False, dtype=np.float32)
    pulse = 0.65 + 0.35 * np.sin(2.0 * np.pi * 0.25 * t)
    pad = (
        0.35 * np.sin(2.0 * np.pi * 110.0 * t)
        + 0.25 * np.sin(2.0 * np.pi * 164.81 * t) * pulse
        + 0.18 * np.sin(2.0 * np.pi * 220.0 * t)
        + 0.12 * np.sin(2.0 * np.pi * 329.63 * t) * (0.5 + 0.5 * np.sin(2.0 * np.pi * 0.12 * t))
    )
    fade = min(n // 6, int(1.0 * sr))
    pad[:fade] *= np.linspace(0.0, 1.0, fade, dtype=np.float32)
    pad[-fade:] *= np.linspace(1.0, 0.0, fade, dtype=np.float32)
    pad = np.clip(pad / max(1e-5, float(np.max(np.abs(pad)))) * 0.82, -0.95, 0.95)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes((pad * 32767).astype(np.int16).tobytes())
    return out_wav


def _mix_audio(audio_path: Path, bgm_path: Path, mixed_audio: Path, duration_sec: float, bgm_volume: float, start_offset: float = 0.0) -> None:
    fade_out_start = max(0.5, round(duration_sec - 1.0, 2))
    fc = (
        f"[0:a]apad=pad_dur=0.9,asplit=2[vo][sc];"
        f"[1:a]volume={bgm_volume},afade=t=in:st=0:d=0.6,afade=t=out:st={fade_out_start}:d=0.9[bg];"
        f"[bg][sc]sidechaincompress=threshold=0.04:ratio=4:attack=25:release=260[bgd];"
        f"[vo][bgd]amix=inputs=2:duration=first:normalize=0[aout]"
    )
    cmd = ["ffmpeg", "-y", "-i", str(audio_path)]
    if start_offset > 0.0:
        cmd.extend(["-ss", f"{start_offset:.2f}"])
    cmd.extend(["-stream_loop", "-1", "-i", str(bgm_path), "-filter_complex", fc, "-map", "[aout]", "-t", str(duration_sec), "-c:a", "libmp3lame", "-b:a", "192k", str(mixed_audio)])
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def validate_rendered_video(video_path: Path) -> dict[str, Any]:
    if not video_path.exists() or video_path.stat().st_size < 60_000:
        raise ValueError(f"Rendered video missing or too small: {video_path}")
    info = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type", "-of", "json", str(video_path)],
            text=True,
        )
    )
    dur = float(info.get("format", {}).get("duration", 0.0))
    return {"duration": round(dur, 2), "size_bytes": video_path.stat().st_size}


def render_science_video(
    audio_path: Path,
    duration_sec: float,
    climax_start_sec: float,
    scenes_payload: list[dict[str, Any]],
    captions_payload: list[dict[str, Any]],
    brand_tag: str,
    pillar_label: str,
    output_mp4: Path,
    bgm_volume: float = 0.18,
    gl_renderer: str = "swangle",
) -> Path:
    output_mp4.parent.mkdir(parents=True, exist_ok=True)
    repo_root = Path(__file__).resolve().parent.parent
    remotion_dir = repo_root / "remotion"
    public_dir = remotion_dir / "public"
    public_dir.mkdir(parents=True, exist_ok=True)

    mixed_audio = public_dir / "mixed_audio.mp3"
    custom_bgm = pick_bgm_track(repo_root / "bgm")
    mixed_ok = False
    if custom_bgm is not None:
        try:
            track_dur = _probe_audio_duration(custom_bgm)
            offset = round(random.uniform(8.0, track_dur - duration_sec - 5.0), 2) if track_dur > duration_sec + 18.0 else 0.0
            _mix_audio(audio_path, custom_bgm, mixed_audio, duration_sec, min(bgm_volume, 0.16), offset)
            mixed_ok = True
        except Exception as exc:
            logger.warning("Custom bgm/ mix failed (%s); falling back to sci-fi pad.", exc)

    if not mixed_ok:
        tmp_bgm = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
        tmp_bgm.close()
        try:
            build_scifi_ambient_pad(duration_sec, Path(tmp_bgm.name))
            _mix_audio(audio_path, Path(tmp_bgm.name), mixed_audio, duration_sec, bgm_volume, 0.0)
        finally:
            Path(tmp_bgm.name).unlink(missing_ok=True)

    props_file = remotion_dir / "render_props.json"
    atomic_write_json(
        props_file,
        {
            "durationSec": duration_sec,
            "climaxStartSec": climax_start_sec,
            "audioUrl": "mixed_audio.mp3",
            "scenes": scenes_payload,
            "captions": captions_payload,
            "brandTag": brand_tag,
            "pillarLabel": pillar_label,
        },
        create_backup=False,
    )
    subprocess.run(
        ["npx", "remotion", "render", "src/index.ts", "ScienceShort", str(output_mp4.resolve()), f"--props={props_file.resolve()}", f"--gl={gl_renderer}"],
        cwd=str(remotion_dir),
        check=True,
    )
    meta = validate_rendered_video(output_mp4)
    logger.info("Rendered Inside & Beyond Short: %.2fs (%.2f MB)", meta["duration"], meta["size_bytes"] / (1024 * 1024))
    return output_mp4
