---
name: claymation-video
description: Generate style-consistent stop-motion claymation explainer videos (Aardman miniature diorama aesthetic). Use when the user wants to plan, storyboard, write T2I/I2V prompts, generate voiceover (e.g. Fish Audio), or assemble short-form/long-form claymation-style videos with cohesive characters, materials, lighting, and pacing.
---

# Claymation Explainer Video Skill

Create visually consistent **stop-motion claymation / miniature diorama** videos (inspired by Aardman Animations' tactile plasticine aesthetic, adapted for fast-paced AI explainer storytelling).

This skill focuses primarily on **visual style consistency** across every shot, while keeping voiceover (Fish Audio, ElevenLabs, MiniMax, Edge-TTS, or human narration) and video generation backends (Kling, Jimeng/即梦, Seedance, Veo, Runway, Hailuo, ComfyUI) completely modular.

## When to Use This Skill

Use this skill when the user wants to:
- Turn a topic, script, or article into a **claymation-style video storyboard** and **shot-by-shot T2I / I2V prompts**.
- Maintain **strict visual, material, lighting, and character consistency** across 15–60+ AI-generated video clips.
- Pair generated claymation clips with **Fish Audio** (or any external TTS) and assemble a polished final MP4 with subtitles, BGM, and optional corner badges.

## End-to-End Workflow

Follow these five stages in order. If the user only asks for one stage (e.g. "just give me the storyboard and prompts"), execute up to that stage and stop cleanly.

### Stage 1: Topic & Pacing Plan
1. Clarify (or infer reasonable defaults for):
   - **Topic & Target Duration**: e.g., 60s (18–24 shots) or 180s (50–65 shots).
   - **Aspect Ratio**: `16:9` (landscape, default) or `9:16` (vertical short-form).
   - **Language**: Chinese (`zh`) or English (`en`) narration/subtitles. Note: **Image/Video prompts are best written in English** (or bilingual EN+ZH for Jimeng/Kling) for maximum clay texture fidelity.
2. Structure the script for high retention:
   - **Hook (0–3s)**: Punchy counter-intuitive question or visual payoff.
   - **Escalating Segments**: 2–3 structured beats (e.g., *Misconception → Reality / Mechanism → Consequence*), each broken into **2.5–4.0 second visual shots**.
   - **One concrete physical action per shot**: Never cram two camera setups or complex dialogue exchanges into one 3-second AI clip.

### Stage 2: Character & World Lock (Consistency Anchor)
Before writing shot prompts, define a **Cast & Set Bible** (see [references/style-bible.md](references/style-bible.md)):
1. **Recurring Characters (1–3 max)**: Define exact head/hair/outfit/color anchors in a reusable `character_token` string (e.g., *short spiky black clay hair, thick dark eyebrows, charcoal matte wool trench coat, dark gloves*).
2. **Environment Palette**: Lock the lighting mood (e.g., *soft overcast miniature studio daylight*, *warm industrial tungsten workshop lamps*, or *cool moonlight diorama*) and primary color palette.
3. **Recommended Production Path**:
   - **Best consistency (T2I → I2V)**: Generate keyframe still images first (using a single Style Anchor + Character Reference), verify visual consistency, then animate each still with Image-to-Video (I2V).
   - **Fast path (Direct T2V)**: Paste the full Style Lock + Character Token into every shot prompt.

### Stage 3: Storyboard & Shot Prompt Generation
Read [references/style-bible.md](references/style-bible.md), [references/prompt-templates.md](references/prompt-templates.md), and [references/storyboard-schema.md](references/storyboard-schema.md) before authoring prompts.

For every shot, output:
- `shot_id`, `duration_sec` (2.5–4.0s), `narration` (spoken line), `subtitle` (6–14 CJK chars or 5–10 English words per line)
- `camera` (shot size + gentle movement)
- `t2i_prompt` (for keyframe image generation)
- `i2v_motion_prompt` (concise physical motion + camera drift for video generation)
- `negative_prompt` (anti-CGI, anti-gloss, **no readable text**)

Save the structured plan as `storyboard.json` (matching [references/storyboard-schema.md](references/storyboard-schema.md)) alongside a human-readable `storyboard.md`.

**Critical Anti-Artifact Rules:**
- **Zero readable text in-frame**: Never ask the image/video model to render legible reports, signs, UI screens, or labels (AI models produce gibberish). Use abstract wavy lines/color blocks in-frame, or overlay clean graphics in post.
- **Keep motion slow and physical**: Prefer *slow dolly-in, gentle pan, hand lowering an object, bubbling clay liquid, nodding, turning a valve*. Avoid whip-pans, fast running, or complex hand-to-hand interactions.
- **Tactile clay physics**: Describe liquids, smoke, fire, and dust as **sculpted clay / cotton wool / plasticine shapes**, not photorealistic VFX.

### Stage 4: Voiceover (Pluggable — Fish Audio Ready)
Voiceover is decoupled from visual generation. The user may:
- Generate audio using **Fish Audio** via `scripts/tts_fish_audio.py` (requires `FISH_API_KEY` and optional `FISH_REFERENCE_ID` for a custom voice model), OR
- Supply their own `voiceover.mp3` / `voiceover.wav` and `subtitles.srt` from Fish Audio Web, ElevenLabs, MiniMax, Edge-TTS, or a human voice actor.

When generating per-shot TTS, adjust each shot's target trim duration to match its audio duration (+0.15s breathing room) so cuts land crisply on narration beats.

### Stage 5: Video Assembly (FFmpeg)
Use `scripts/assemble_video.py` to compile generated clips into the final video:
- Normalizes resolution (`1920x1080` or `1080x1920`) and frame rate.
- Supports optional `--stop-motion-fps 12` (or `15`) to give smooth 30fps AI clips an authentic stop-motion cadence while keeping the container at 30fps.
- Burns in clean bottom-centered bold white subtitles with dark outline/shadow (`.srt`).
- Optionally adds a subtle top-left corner badge (e.g., `科普内容 无不良引导 请勿模仿`).
- Mixes voiceover + auto-ducked BGM (`--bgm`, `--bgm-volume 0.14`) and normalizes loudness.

## Reference Files

- [references/style-bible.md](references/style-bible.md) — Core Aardman claymation material, character, lighting, camera, and negative prompt rules.
- [references/prompt-templates.md](references/prompt-templates.md) — Copy-pasteable prompt formulas tuned for Kling, Jimeng (即梦), Seedance, Veo, Midjourney, and Flux.
- [references/storyboard-schema.md](references/storyboard-schema.md) — JSON & Markdown storyboard format, shot pacing, and subtitle density rules.
- [scripts/tts_fish_audio.py](scripts/tts_fish_audio.py) — Standalone Fish Audio TTS generator (full script or per-shot).
- [scripts/assemble_video.py](scripts/assemble_video.py) — Standalone FFmpeg video assembler.
