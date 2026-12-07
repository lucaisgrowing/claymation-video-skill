# Claymation Explainer Video Skill (`claymation-video`)

一个通用的 **AI Agent Skill**（遵循 [Agent Skills](https://agentskills.io) 标准，兼容 **Claude Code / Codex / Antigravity / Cursor / OpenCode**），用于稳定生成**阿德曼定格黏土动画 × 微缩实景模型风**的科普/故事短视频分镜与提示词，并提供 **Fish Audio 配音 + FFmpeg 自动合成** 脚本。

> 重点锁定**跨镜头视觉风格一致性**（手工哑光黏土材质、阿德曼大眼黏土人、微缩模型布景、浅景深棚拍光、零画面乱码），配音和视频生成后端完全解耦，可自由搭配 **Fish Audio / ElevenLabs / MiniMax** 与 **即梦 / 可灵 / Seedance / Veo / Midjourney + I2V**。

---

## 快速安装 (Install)

### 方式 1：使用 `skills` CLI（推荐，一键安装到各 Agent）

```bash
npx skills add lucaisgrowing/claymation-video-skill
```

### 方式 2：手动复制到对应 Agent 的 skills 目录

```bash
git clone https://github.com/lucaisgrowing/claymation-video-skill.git

# Claude Code
cp -r claymation-video-skill/skills/claymation-video ~/.claude/skills/

# Codex / OpenCode / 通用 .agents
cp -r claymation-video-skill/skills/claymation-video ~/.agents/skills/

# Cursor
cp -r claymation-video-skill/skills/claymation-video ~/.cursor/skills/
```

---

## 目录结构

```text
.
├── skills/
│   └── claymation-video/
│       ├── SKILL.md                          # Agent 通用核心指令（5 阶段工作流）
│       ├── references/
│       │   ├── style-bible.md                # 黏土定格动画视觉规范（材质/人物/光影/防乱码铁律）
│       │   ├── prompt-templates.md           # 中英双语 T2I / I2V / T2V 提示词模板（适配即梦/可灵/Veo/MJ）
│       │   └── storyboard-schema.md          # 分镜 JSON / Markdown 规范与 2.5-4s 节奏标准
│       └── scripts/
│           ├── tts_fish_audio.py             # Fish Audio 逐镜配音 + 自动对齐 SRT 字幕（零第三方依赖）
│           └── assemble_video.py             # FFmpeg 成片合成（可选 12fps 定格抽帧 + 字幕 + 角标 + BGM 混音）
└── examples/
    └── sample-storyboard.json                # 示例分镜 JSON
```

---

## 核心特性

1. **强视觉风格锁（Style Bible）**
   - 固化「阿德曼式定格黏土动画 + 微缩实景模型」核心材质词、角色锚点（Character Token）与光影镜头规范。
   - **去 AI 乱码铁律**：强制禁止画面内出现可读文字/报表/路牌，避免 AI 视频常见文字崩坏，需要文字时由后期字幕/叠字渲染。
   - **推荐 T2I → I2V 两段式管线**：先统一抽首帧图锁定画风与角色，再图生视频，大幅降低跨镜头造型漂移。
2. **配音完全解耦（原生支持 Fish Audio）**
   - 内置 `tts_fish_audio.py`，读取 `storyboard.json` 逐镜调用 Fish Audio API 生成配音，并自动反算每镜时长与精确时间轴 `subtitles.srt`。
   - 也可以直接跳过脚本，用 Fish Audio 网页版、MiniMax、ElevenLabs 或真人配音导出 `.mp3` + `.srt`。
3. **一键 FFmpeg 成片（含定格动画抽帧滤镜）**
   - 内置 `assemble_video.py`，支持统一分辨率（`1920x1080` / `1080x1920`）、可选 `--stop-motion-fps 12` 赋予顺滑 AI 视频真实的定格动画顿挫感、自动烧录粗白黑边字幕、左上角免责声明角标及 BGM 混音响度标准化。

---

## 使用示例

### 1. 让 Agent 生成分镜与风格一致的 Prompt

安装 Skill 后，直接对你的 Agent 说：

> 用 claymation-video skill，帮我做一个 60 秒横屏科普视频的分镜和即梦/可灵提示词，主题是《为什么微波炉不能放金属？》，输出 `storyboard.json` 和 Markdown 分镜表。

### 2. 用 Fish Audio 生成逐镜配音与字幕（可选）

```bash
export FISH_API_KEY="your_fish_audio_api_key"
export FISH_REFERENCE_ID="your_voice_model_id" # 可选：指定自定义音色

python3 skills/claymation-video/scripts/tts_fish_audio.py \
  --storyboard examples/sample-storyboard.json \
  --out-dir build/audio
```

### 3. 用 FFmpeg 合成最终视频（支持 12fps 定格质感）

把生成好的分镜视频按 `clips/01.mp4`, `clips/02.mp4` ... 放好后执行：

```bash
python3 skills/claymation-video/scripts/assemble_video.py \
  --storyboard build/audio/storyboard_timed.json \
  --voiceover build/audio/voiceover.mp3 \
  --bgm assets/bgm.mp3 \
  --subtitles build/audio/subtitles.srt \
  --corner-badge "科普内容 无不良引导 请勿模仿" \
  --stop-motion-fps 12 \
  --output build/final_claymation.mp4
```

---

## License

MIT
