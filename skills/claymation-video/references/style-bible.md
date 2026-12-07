# Claymation Style Bible (Visual Consistency Specification)

This document defines the exact visual DNA required to keep every shot looking like it belongs to the same handcrafted **stop-motion claymation miniature film**.

---

## 1. Core Aesthetic Anchor

- **Style**: Aardman-inspired handcrafted stop-motion claymation miniature diorama (`stop-motion claymation`, `handcrafted plasticine / polymer clay`, `miniature tabletop set`).
- **Surface Texture**: Matte, slightly waxy clay with subtle hand-sculpted imperfections, faint thumbprints, and soft beveled edges.
- **What It Is NOT**:
  - NOT glossy 3D CGI / Pixar / Disney / Unreal Engine 5 / Octane render.
  - NOT photorealistic human skin, hair strands, or real fabric weave.
  - NOT 2D anime, cel-shading, paper-cut, or LEGO.

## 2. Character Design Rules

To prevent character drift across shots, enforce these proportions and features:

- **Proportions**: Stylized `1:3.5` to `1:4` head-to-body ratio. Slightly chunky limbs, rounded joints, stubby articulated clay fingers.
- **Face**:
  - Oversized expressive **white sclera eyes with distinct round black pupils** (key Aardman signature).
  - Thick sculpted clay eyebrows that convey strong emotion (shock, suspicion, determination, smugness).
  - Prominent rounded clay nose and protruding rounded ears.
  - Matte clay skin with subtle warm blush/shading (no pores, no specular gloss).
- **Clothing & Props**:
  - Thick molded clay garments with simplified sculpted folds and matte painted details (hard hats, blue work coveralls, police uniforms, hazmat suits, aprons, wool coats).
  - Props look hand-molded and slightly oversized so they read clearly in 2.5–4s shots.

### Character Token Pattern
Define every recurring character once and paste their token verbatim into every shot they appear in:

```text
[CHAR_A]: claymation man in his 30s, thick dark sculpted eyebrows, wide expressive white eyes with round black pupils, short messy black clay hair, matte dark charcoal wool trench coat, matte black clay gloves
```

## 3. Miniature Environment & Material Rules

- **Architecture & Props**: Built like physical tabletop miniature sets—rough hand-molded concrete tanks, miniature painted metal pipes with sculpted rust texture, tiny clay roof tiles, hand-carved wooden fences, matte painted walls.
- **Liquids, Smoke & Fire (Crucial!)**:
  - Water / Acid / Mud: **Thick sculpted plasticine waves, ripples, and molded bubbles** (opaque or semi-matte clay look, never photorealistic fluid simulation).
  - Steam / Smoke: **Fluffy cotton wool tufts or matte clay clouds**.
  - Rust / Sludge / Dirt: Chunky textured clay patches and small sculpted crumbs.
- **Nature & Foliage**: Clustered matte clay spheres/blobs for bushes and trees, hand-rolled clay pebbles, textured clay soil.

## 4. Lighting & Cinematography

- **Lighting**: Realistic miniature studio photography lighting:
  - Soft directional key light (simulating sunlight through factory windows or outdoor daylight on a tabletop set).
  - Practical warm-cool contrast (e.g., cool blue-gray industrial shadows + warm yellow safety rails/lamps; or cool moonlit night set with warm car headlights/desk lamp).
  - Rich ambient occlusion in clay crevices; soft natural shadows grounding characters onto the miniature floor.
- **Lens & Depth of Field**:
  - **Macro / tilt-shift miniature lens feel**: shallow depth of field with gently blurred foreground/background edges to sell the physical miniature scale.
- **Framing & Shot Mix** (vary across consecutive shots to keep energy high):
  - `Wide Isometric / Establishing` (miniature village, factory hall, hillside road)
  - `Medium Action` (character pushing, inspecting, arguing, opening a valve)
  - `Close-Up Tactile Detail` (scraping sludge off a clay pipe, bubbling clay surface, gloved hand turning a bolt)
  - `Over-the-Shoulder / Reaction` (two clay police officers watching a miniature monitor, villagers confronting an inspector)

## 5. Motion & Stop-Motion Cadence

- **Camera Movement**: Keep movements slow and deliberate (`slow dolly-in`, `gentle lateral pan`, `locked-off static diorama camera`, `subtle crane-down`).
- **Character Motion**: Simple, readable, slightly weighty physical gestures (1 action per shot).
- **Avoid**: Whip-pans, 360° orbits, fast running/fighting, rapid zooming, or complex multi-character choreography.
- **Optional Post-Processing Cadence**: Stepping AI-generated 24/30fps clips down to **12fps or 15fps** (via FFmpeg `fps=12` inside a 30fps container) immediately enhances the authentic stop-motion feel and hides minor AI frame-interpolation morphing.

## 6. Strict Negative Constraints (Anti-Artifact Rules)

Always include these protections:

1. **No Readable Text**: Never prompt for legible words, numbers, tables, or signs in the video frame. If a shot involves a document, clipboard, or wall sign, explicitly specify *"blank paper with abstract wavy clay-painted lines, no readable text or letters"* and add any needed Chinese/English labels in post-production.
2. **Universal Negative Prompt**:
   ```text
   photorealistic, real human, 3D CGI render, Unreal Engine, glossy plastic, smooth Pixar style, anime, 2D illustration, cel shaded, readable text, letters, numbers, watermark, logo, blurry, distorted fingers, extra limbs, fast motion blur
   ```
