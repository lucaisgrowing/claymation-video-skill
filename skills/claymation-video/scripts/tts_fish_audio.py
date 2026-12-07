#!/usr/bin/env python3
"""
Generate per-shot voiceover audio and synced SRT subtitles using Fish Audio API.
Zero third-party Python dependencies (uses stdlib + ffmpeg/ffprobe).

Usage:
  export FISH_API_KEY="your_api_key"
  export FISH_REFERENCE_ID="optional_voice_model_id"
  python3 tts_fish_audio.py --storyboard storyboard.json --out-dir build/audio
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

FISH_TTS_URL = "https://api.fish.audio/v1/tts"


def probe_duration(media_path: Path) -> float:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        str(media_path),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return float(result.stdout.strip())


def format_srt_time(seconds: float) -> str:
    ms_total = max(0, int(round(seconds * 1000)))
    hours, rem = divmod(ms_total, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def synthesize_fish_audio(
    text: str,
    out_path: Path,
    api_key: str,
    reference_id: str | None = None,
    model: str = "speech-1.6",
    audio_format: str = "mp3",
) -> None:
    payload: dict[str, object] = {
        "text": text,
        "format": audio_format,
        "mp3_bitrate": 128,
        "normalize": True,
    }
    if reference_id:
        payload["reference_id"] = reference_id

    body = json.dumps(payload).encode("utf-8")
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "model": model,
    }
    req = urllib.request.Request(FISH_TTS_URL, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            out_path.write_bytes(resp.read())
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Fish Audio API error {exc.code}: {detail}") from exc


def concat_audio(audio_files: list[Path], out_path: Path, pad_sec: float) -> None:
    if not audio_files:
        raise ValueError("No audio files to concatenate.")

    filter_parts: list[str] = []
    inputs: list[str] = []
    for idx, path in enumerate(audio_files):
        inputs.extend(["-i", str(path)])
        if pad_sec > 0 and idx < len(audio_files) - 1:
            filter_parts.append(f"[{idx}:a]apad=pad_dur={pad_sec:.3f}[a{idx}]")
        else:
            filter_parts.append(f"[{idx}:a]anull[a{idx}]")

    concat_inputs = "".join(f"[a{i}]" for i in range(len(audio_files)))
    filter_complex = ";".join(filter_parts) + f";{concat_inputs}concat=n={len(audio_files)}:v=0:a=1[out]"

    cmd = [
        "ffmpeg",
        "-y",
        *inputs,
        "-filter_complex",
        filter_complex,
        "-map",
        "[out]",
        "-c:a",
        "libmp3lame",
        "-b:a",
        "192k",
        str(out_path),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Fish Audio TTS from storyboard.json")
    parser.add_argument("--storyboard", required=True, type=Path, help="Path to storyboard.json")
    parser.add_argument("--out-dir", default=Path("build/audio"), type=Path, help="Output directory")
    parser.add_argument("--reference-id", default=os.environ.get("FISH_REFERENCE_ID"), help="Fish Audio voice reference_id")
    parser.add_argument("--model", default="speech-1.6", help="Fish Audio model header (default: speech-1.6)")
    parser.add_argument("--pad-sec", type=float, default=0.15, help="Pause between shots in seconds (default: 0.15)")
    args = parser.parse_args()

    api_key = os.environ.get("FISH_API_KEY")
    if not api_key:
        print("Error: FISH_API_KEY environment variable is required.", file=sys.stderr)
        return 1

    data = json.loads(args.storyboard.read_text(encoding="utf-8"))
    shots = data.get("shots", [])
    if not shots:
        print("Error: storyboard contains no shots.", file=sys.stderr)
        return 1

    args.out_dir.mkdir(parents=True, exist_ok=True)
    shot_audio_files: list[Path] = []
    srt_entries: list[str] = []
    cursor = 0.0

    for idx, shot in enumerate(shots, start=1):
        shot_id = str(shot.get("id", f"{idx:02d}"))
        narration = (shot.get("narration") or "").strip()
        subtitle = (shot.get("subtitle") or narration).strip()
        if not narration:
            continue

        shot_mp3 = args.out_dir / f"shot_{shot_id}.mp3"
        print(f"[{shot_id}] Synthesizing: {narration}")
        synthesize_fish_audio(
            text=narration,
            out_path=shot_mp3,
            api_key=api_key,
            reference_id=args.reference_id,
            model=args.model,
        )
        dur = probe_duration(shot_mp3)
        shot["duration_sec"] = round(dur + (args.pad_sec if idx < len(shots) else 0.0), 3)
        shot["audio_path"] = str(shot_mp3)
        shot_audio_files.append(shot_mp3)

        start_ts = format_srt_time(cursor)
        end_ts = format_srt_time(cursor + dur)
        srt_entries.append(f"{len(srt_entries) + 1}\n{start_ts} --> {end_ts}\n{subtitle}\n")
        cursor += dur + args.pad_sec

    voiceover_path = args.out_dir / "voiceover.mp3"
    concat_audio(shot_audio_files, voiceover_path, args.pad_sec)

    srt_path = args.out_dir / "subtitles.srt"
    srt_path.write_text("\n".join(srt_entries), encoding="utf-8")

    timed_sb_path = args.out_dir / "storyboard_timed.json"
    timed_sb_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Done!\n  Voiceover: {voiceover_path}\n  Subtitles: {srt_path}\n  Timed JSON: {timed_sb_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
