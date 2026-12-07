# Storyboard Schema & Pacing Rules

Store every project's shot plan as a JSON file (`storyboard.json`) so both humans and automated scripts (`tts_fish_audio.py`, `assemble_video.py`, or custom API runners) can consume it cleanly.

---

## 1. Pacing & Subtitle Density Rules

- **Shot Duration**: `2.5s` to `4.0s` per shot (sweet spot: `3.0s`).
  - Hook shots (`01–02`): `1.5s–2.5s` for immediate visual energy.
  - Establishing diorama shots: `3.5s–4.5s` so viewers can appreciate the miniature set.
- **Narration Rate**:
  - Chinese: ~`4.5–5.5` characters per second (`12–18` chars per 3s shot).
  - English: ~`2.5–3.2` words per second (`8–11` words per 3s shot).
- **Subtitle Formatting**:
  - Single line at bottom center.
  - Max `14` CJK characters or `42` Latin characters per subtitle cue (split long lines into two timed cues within the same shot if needed).
  - Style: Bold sans-serif, pure white fill (`#FFFFFF`), crisp black outline (`2–3px`) + subtle drop shadow.

---

## 2. `storyboard.json` Schema

```json
{
  "project_title": "Why Claymation Explainers Work",
  "aspect_ratio": "16:9",
  "resolution": "1920x1080",
  "stop_motion_fps": 12,
  "corner_badge": "科普内容 无不良引导 请勿模仿",
  "style_anchor": "Stop-motion claymation miniature diorama style, Aardman-inspired handcrafted matte polymer clay textures with subtle sculpting marks, expressive wide white eyes and round black pupils, macro shallow depth of field, soft realistic studio lighting, no readable text or letters.",
  "negative_prompt": "photorealistic, 3D CGI render, glossy plastic, Pixar, anime, readable text, letters, numbers, watermark, logo, distorted fingers, fast motion blur",
  "characters": {
    "CHAR_A": "claymation worker in his 30s, thick dark eyebrows, wide expressive white eyes with round black pupils, yellow matte clay hard hat, blue sculpted coveralls, matte gray work gloves"
  },
  "shots": [
    {
      "id": "01",
      "segment": "hook",
      "duration_sec": 3.0,
      "narration": "为什么看起来很简单的事，真正做起来却处处翻车？",
      "subtitle": "为什么看起来很简单却处处翻车？",
      "camera": "Medium wide shot, slow dolly-in",
      "sfx": "whoosh_intro",
      "t2i_prompt": "...",
      "i2v_motion_prompt": "...",
      "clip_path": "clips/01.mp4"
    }
  ]
}
```

---

## 3. Human-Readable `storyboard.md` Table Format

Alongside `storyboard.json`, present a concise Markdown table so the user can review pacing and copy prompts immediately:

| Shot | Dur | Narration / Subtitle | Camera & Action | T2I Keyframe Prompt | I2V Motion Prompt |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `01` | `3.0s` | ... | ... | ... | ... |
