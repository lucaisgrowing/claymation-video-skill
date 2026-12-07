#!/usr/bin/env python3
"""
Assemble claymation shot clips into a cohesive final MP4 using FFmpeg.
Supports:
  - Resolution & aspect ratio normalization (16:9 or 9:16)
  - Optional stop-motion frame-rate cadence (e.g., 12fps inside a 30fps container)
  - External voiceover (Fish Audio / ElevenLabs / human) + BGM mixing
  - Bold white bottom-centered subtitles (.srt)
  - Optional top-left corner badge (e.g. disclaimer text)

Zero third-party Python dependencies (requires ffmpeg & ffprobe in PATH).
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path


def run(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed:\n{' '.join(cmd)}\n\n{proc.stderr}")


def escape_ffmpeg_path(path: Path) -> str:
    s = str(path.resolve())
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def escape_drawtext(text: str) -> str:
    return (
        text.replace("\\", "\\\\")
        .replace(":", "\\:")
        .replace("'", "\\'")
        .replace("%", "\\%")
    )


def load_clips(storyboard: Path | None, clips_dir: Path | None) -> list[tuple[Path, float | None]]:
    items: list[tuple[Path, float | None]] = []
    if storyboard:
        data = json.loads(storyboard.read_text(encoding="utf-8"))
        base = storyboard.parent
        for shot in data.get("shots", []):
            raw_path = shot.get("clip_path")
            if not raw_path:
                continue
            p = Path(raw_path)
            if not p.is_absolute():
                p = (base / p).resolve()
            if not p.exists():
                raise FileNotFoundError(f"Missing clip for shot {shot.get('id')}: {p}")
            dur = shot.get("duration_sec")
            items.append((p, float(dur) if dur else None))
    elif clips_dir:
        for p in sorted(clips_dir.glob("*.mp4")):
            items.append((p.resolve(), None))
    else:
        raise ValueError("Provide either --storyboard or --clips-dir.")

    if not items:
        raise ValueError("No video clips found.")
    return items


def normalize_clip(
    src: Path,
    dst: Path,
    width: int,
    height: int,
    duration: float | None,
    stop_motion_fps: int | None,
    output_fps: int,
) -> None:
    vf_parts = [
        f"scale={width}:{height}:force_original_aspect_ratio=increase",
        f"crop={width}:{height}",
        "setsar=1",
    ]
    if stop_motion_fps and stop_motion_fps < output_fps:
        # Posterize time to give smooth AI clips a handcrafted stop-motion cadence
        vf_parts.append(f"fps={stop_motion_fps}")
    vf_parts.append(f"fps={output_fps}")

    cmd = ["ffmpeg", "-y", "-i", str(src)]
    if duration is not None:
        cmd.extend(["-t", f"{duration:.3f}"])
    cmd.extend(
        [
            "-an",
            "-vf",
            ",".join(vf_parts),
            "-c:v",
            "libx264",
            "-preset",
            "fast",
            "-crf",
            "18",
            "-pix_fmt",
            "yuv420p",
            str(dst),
        ]
    )
    run(cmd)


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble claymation video clips with FFmpeg")
    parser.add_argument("--storyboard", type=Path, help="Path to storyboard.json")
    parser.add_argument("--clips-dir", type=Path, help="Directory of numbered .mp4 clips (used if no --storyboard)")
    parser.add_argument("--voiceover", type=Path, help="Voiceover audio file (.mp3/.wav)")
    parser.add_argument("--bgm", type=Path, help="Optional background music (.mp3/.wav)")
    parser.add_argument("--bgm-volume", type=float, default=0.14, help="BGM volume relative to voiceover (default: 0.14)")
    parser.add_argument("--subtitles", type=Path, help="Optional .srt subtitles file")
    parser.add_argument("--corner-badge", default="", help="Optional top-left corner text (e.g. disclaimer)")
    parser.add_argument("--font-file", type=Path, help="Optional TTF/OTF font file for corner badge")
    parser.add_argument("--resolution", default="1920x1080", help="Output WxH (default: 1920x1080)")
    parser.add_argument("--stop-motion-fps", type=int, default=0, help="Optional posterize fps (e.g. 12 or 15; 0 disables)")
    parser.add_argument("--fps", type=int, default=30, help="Output container fps (default: 30)")
    parser.add_argument("--output", required=True, type=Path, help="Output MP4 path")
    args = parser.parse_args()

    try:
        width_s, height_s = args.resolution.lower().split("x")
        width, height = int(width_s), int(height_s)
    except ValueError:
        print("Error: --resolution must be formatted as WIDTHxHEIGHT, e.g. 1920x1080", file=sys.stderr)
        return 1

    clips = load_clips(args.storyboard, args.clips_dir)
    args.output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="claymation_build_") as tmp:
        tmp_dir = Path(tmp)
        concat_lines: list[str] = []

        for idx, (clip_path, dur) in enumerate(clips, start=1):
            norm_path = tmp_dir / f"norm_{idx:03d}.mp4"
            print(f"[{idx}/{len(clips)}] Normalizing {clip_path.name} (dur={dur or 'full'})")
            normalize_clip(
                src=clip_path,
                dst=norm_path,
                width=width,
                height=height,
                duration=dur,
                stop_motion_fps=args.stop_motion_fps or None,
                output_fps=args.fps,
            )
            concat_lines.append(f"file '{norm_path.as_posix()}'")

        concat_txt = tmp_dir / "concat.txt"
        concat_txt.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")

        stitched_mp4 = tmp_dir / "stitched.mp4"
        run(
            [
                "ffmpeg",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(concat_txt),
                "-c",
                "copy",
                str(stitched_mp4),
            ]
        )

        cmd = ["ffmpeg", "-y", "-i", str(stitched_mp4)]
        input_idx = 1
        vo_idx: int | None = None
        bgm_idx: int | None = None

        if args.voiceover:
            cmd.extend(["-i", str(args.voiceover)])
            vo_idx = input_idx
            input_idx += 1

        if args.bgm:
            cmd.extend(["-stream_loop", "-1", "-i", str(args.bgm)])
            bgm_idx = input_idx
            input_idx += 1

        vf_filters: list[str] = []
        if args.corner_badge:
            badge_text = escape_drawtext(args.corner_badge)
            font_opt = f":fontfile='{escape_ffmpeg_path(args.font_file)}'" if args.font_file else ""
            vf_filters.append(
                f"drawtext=text='{badge_text}'{font_opt}:x=28:y=22:fontsize=24:"
                "fontcolor=white@0.88:shadowcolor=black@0.75:shadowx=2:shadowy=2"
            )

        if args.subtitles:
            srt_escaped = escape_ffmpeg_path(args.subtitles)
            style = (
                "FontSize=24,Bold=1,PrimaryColour=&H00FFFFFF,"
                "OutlineColour=&H00000000,BackColour=&H80000000,"
                "BorderStyle=1,Outline=2.5,Shadow=1.5,Alignment=2,MarginV=36"
            )
            vf_filters.append(f"subtitles='{srt_escaped}':force_style='{style}'")

        filter_complex_parts: list[str] = []
        video_map = "0:v"
        if vf_filters:
            filter_complex_parts.append(f"[0:v]{','.join(vf_filters)}[vout]")
            video_map = "[vout]"

        audio_map: str | None = None
        if vo_idx is not None and bgm_idx is not None:
            filter_complex_parts.append(
                f"[{bgm_idx}:a]volume={args.bgm_volume:.3f}[bgm];"
                f"[{vo_idx}:a][bgm]amix=inputs=2:duration=first:dropout_transition=2,loudnorm=I=-16:TP=-1.5:LRA=11[aout]"
            )
            audio_map = "[aout]"
        elif vo_idx is not None:
            filter_complex_parts.append(f"[{vo_idx}:a]loudnorm=I=-16:TP=-1.5:LRA=11[aout]")
            audio_map = "[aout]"
        elif bgm_idx is not None:
            filter_complex_parts.append(f"[{bgm_idx}:a]volume={args.bgm_volume:.3f}[aout]")
            audio_map = "[aout]"

        if filter_complex_parts:
            cmd.extend(["-filter_complex", ";".join(filter_complex_parts)])

        cmd.extend(["-map", video_map])
        if audio_map:
            cmd.extend(["-map", audio_map, "-c:a", "aac", "-b:a", "192k", "-shortest"])

        cmd.extend(
            [
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "19",
                "-pix_fmt",
                "yuv420p",
                "-movflags",
                "+faststart",
                str(args.output),
            ]
        )

        print(f"Rendering final video -> {args.output}")
        run(cmd)

    print("Done!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
