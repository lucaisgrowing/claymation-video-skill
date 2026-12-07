# Claymation Prompt Templates

Use these templates to generate consistent **Text-to-Image (T2I)** keyframes and **Image-to-Video (I2V)** / **Text-to-Video (T2V)** clips across mainstream AI tools.

---

## 1. Universal Master Style Block (English — Recommended)

Append this block to every T2I and T2V prompt to lock visual consistency:

```text
Stop-motion claymation miniature diorama style, Aardman-inspired handcrafted plasticine and matte polymer clay textures with subtle sculpting marks and faint fingerprints, stylized clay figures with expressive wide white eyes and round black pupils, tabletop miniature set with tactile handmade props, shallow depth of field macro miniature photography, soft realistic studio lighting with natural shadows, cinematic 16:9 composition, no readable text or letters anywhere in frame.
```

### Universal Chinese Style Block (For Jimeng / 即梦, Kling / 可灵, Hailuo / 海螺)

```text
阿德曼风格定格黏土动画，微缩实景模型质感，手工超轻黏土和哑光橡皮泥材质，表面带有细腻的手工捏制纹理与轻微指纹质感，大眼睛圆瞳孔黏土小人，微距移轴浅景深镜头，柔和写实棚拍自然光影，16:9横屏电影构图，画面中绝对不要出现任何可读文字、字母或数字。
```

---

## 2. Recommended Two-Step Pipeline (T2I → I2V)

Generating **still keyframes first** and animating them with **I2V** gives far better style and character consistency than direct T2V.

### Step A: Keyframe Still Prompt (T2I — Midjourney / Flux / Jimeng / Nano Banana)

```text
[SHOT_SIZE & ANGLE], [CHARACTER_TOKEN or SUBJECT] [STATIC POSE / MID-ACTION MOMENT], inside [MINIATURE ENVIRONMENT DETAILS with clay materials & colors], [FOREGROUND / BACKGROUND DEPTH ELEMENTS], [LIGHTING MOOD]. Stop-motion claymation miniature diorama style, Aardman-inspired handcrafted matte polymer clay textures with subtle sculpting marks, expressive wide white eyes and round black pupils, macro miniature lens with shallow depth of field, soft realistic studio lighting, no readable text or letters, no watermark --ar 16:9
```

**Example (Industrial Workshop Shot):**
> Medium wide shot, two claymation factory workers in blue matte clay coveralls and yellow sculpted hard hats standing by a safety railing, scraping thick dark matte clay sludge off a rusted clay steel pipe suspended on miniature chains over a rectangular concrete tank filled with sculpted gray-green clay liquid. Miniature industrial workshop with yellow railings and bright factory windows in soft background blur, natural overhead studio daylight. Stop-motion claymation miniature diorama style, Aardman-inspired handcrafted matte polymer clay textures with subtle sculpting marks, expressive wide white eyes and round black pupils, macro miniature lens with shallow depth of field, no readable text or letters.

### Step B: Motion Prompt (I2V — Kling / Jimeng / Seedance / Veo / Runway)

Keep I2V prompts **short, physical, and focused purely on motion + camera** (do not re-describe the whole scene):

```text
Stop-motion claymation animation. [PRIMARY SUBJECT MOTION in 1 simple continuous action]. [SECONDARY ENVIRONMENTAL MOTION: e.g. slow bubbling clay liquid / drifting cotton steam]. Camera performs a [SLOW CAMERA MOVE: slow dolly-in / gentle pan right / locked-off static shot]. Tactile handcrafted stop-motion movement, maintain exact clay textures and character appearance, no morphing.
```

**Example:**
> Stop-motion claymation animation. The clay worker in the yellow hard hat slowly scrapes dark clay sludge along the suspended pipe with a miniature scraper while the pipe sways slightly on its chains. Soft cotton-like steam drifts gently upward from the tank below. Camera performs a very slow dolly-in. Tactile handcrafted stop-motion movement, maintain exact clay textures and character appearance.

---

## 3. Direct Text-to-Video Template (T2V — Veo / Seedance / Kling / Jimeng)

When skipping T2I and generating video directly:

```text
[SHOT_SIZE], [CAMERA MOVEMENT]. [CHARACTER_TOKEN] [SINGLE CLEAR ACTION] in [MINIATURE CLAY ENVIRONMENT]. [SECONDARY CLAY MOTION]. [LIGHTING]. Stop-motion claymation miniature diorama style, handcrafted matte polymer clay textures with subtle sculpting imperfections, Aardman-style expressive clay characters, macro shallow depth of field, tactile stop-motion cadence, no readable text or letters in frame.
```

---

## 4. Platform-Specific Tips

| Tool | Recommended Settings | Notes |
| :--- | :--- | :--- |
| **Kling (可灵)** | I2V, 5s clip, Creativity/Relevance ~0.5–0.6, trim to 2.5–4s in assembly | Strong physical motion; keep negative prompt explicit (`readable text, glossy CGI, morphing`). |
| **Jimeng (即梦) / Seedance** | T2I (3.0/4.0) → I2V, 16:9, 5s clip | Responds great to bilingual or Chinese prompts using `阿德曼定格黏土动画` + `微缩模型`. |
| **Veo (Veo 3 / 3.1)** | Direct T2V or Image-to-Video, 16:9 | Excellent miniature lighting and tactile clay physics; explicitly add `no dialogue, ambient sound only` if you are supplying your own Fish Audio voiceover. |
| **Midjourney + I2V** | `--sref` (style reference) + `--cref` / Omni Reference | Lock one hero claymation frame as `--sref` across all 40–60 shots for near-100% style uniformity. |
| **ComfyUI (Flux + Wan/LTX)** | Fixed seed + Claymation LoRA + IP-Adapter | Best local reproducible pipeline for batch-rendering 50+ shots. |
