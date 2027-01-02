# 🎮 Game assets & Live2D

[← Back to README](../README.md)

🍌 **Browse 3,700+ prompts in the [Nor Canvas prompt library](https://norcanvas.com/prompts)** - or try any prompt on [Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts), an infinite canvas for AI images with Nano Banana 3 (1K-8K, layers, transparent PNG) built in.

### Generate a sprite sheet and encoded sound together

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-10/2130742061485711704/gallery.gif" alt="Generate a sprite sheet and encoded sound together" width="420">

`hex-lock` `layers` `mask` `multi-ref` `text-render` `transparent`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Isolated on a transparent background with a true transparent alpha channel (no white background, no checkerboard pattern, no solid backdrop behind the sprites). Create a single 3:4 vertical composite image containing two tightly synchronized zones:

TOP 75% (EXACT 1:1 SQUARE SPRITE SHEET ON TRUE TRANSPARENT BACKGROUND):
A vibrant crimson-red northern cardinal with a sharp black face mask and pointed crest, perched steadily on a small mossy pixel woodland twig with two tiny green leaves.
Arrange exactly 9 sequential animation frames in a strict 3x3 grid of 9 equal invisible square cells, reading left-to-right, top-to-bottom (Row 1: Frames 1, 2, 3; Row 2: Frames 4, 5, 6; Row 3: Frames 7, 8, 9). Crisp 16-bit SNES/GBA pixel art with clean dark pixel outlines, sharp unblurred pixel clusters, rich retro colors, consistent sprite scale, fixed camera viewpoint, and identical invisible ground/anchor level across all 9 frames so the animation loops smoothly without jitter. Keep generous empty transparent margin (at least 15% padding on all four sides) inside every cell so sparks, wings, splashes, flames, or lightning never touch or cross cell boundaries. Zero grid lines, zero cell borders, zero divider rules, zero frame numbers, zero text, zero comic sound words, and zero floating musical note icons anywhere.

Frame-by-frame motion:
- Frame 1 (top-left, 0-11% time): Cardinal perched quietly in crisp side profile, beak closed, feathers smooth.
- Frame 2 (top-center, 11-22%): Cardinal puffs its chest slightly and tilts its head upward, preparing to sing, beak still closed.
- Frame 3 (top-right, 22-33%): First whistled note—beak opens wide, throat puffed, wings lifted slightly.
- Frame 4 (mid-left, 33-44%): Brief breath between notes—beak nearly closed, tail dipping lightly.
- Frame 5 (mid-center, 44-56%): Second higher soaring note—beak wide open tilted skyward, wings fluttering excitedly.
- Frame 6 (mid-right, 56-67%): Quick transition pause—wings tucking half-way in, head leveling.
- Frame 7 (bottom-left, 67-78%): Third sweeping trill note—beak open wide, crest tall, gentle wing flutter.
- Frame 8 (bottom-center, 78-89%): Beak snapping shut, wings folding neatly against body.
- Frame 9 (bottom-right, 89-100%): Cardinal perched calmly and silently back in resting pose.

BOTTOM 25% (FULL-WIDTH 3:1 PURE BLACK STFT AUDIO SPECTROGRAM):
The bottom 25% of the canvas is a seamless, full-width edge-to-edge pure #000000 solid black rectangular scientific STFT audio spectrogram plot (single continuous uninterrupted time-frequency image from the left edge to the right edge, NOT split into 9 boxes). Horizontal X-axis = linear time synchronized strictly to the 9 sprite frames from Frame 1 at the far left edge (0%) to Frame 9 at the far right edge (100%). Vertical Y-axis = logarithmic frequency from 250 Hz at the bottom edge to 9600 Hz at the top edge of the spectrogram strip. Render acoustic energy strictly in a scientific Inferno/Magma heat palette where pure #000000 black = silence, deep violet/indigo = very quiet, magenta/crimson = soft, bright orange = moderate, and glowing pale yellow-white = loudest peak. Keep silent regions pure #000000 black.

Exact time-frequency acoustic content aligned to Frames 1 through 9:
- Far left (0-22%, Frames 1-2) and far right (78-100%, Frames 8-9): Pure #000000 black silence.
- Three distinct separated melodic whistled bird-call phrases across 22-78% (Frames 3, 5, and 7) separated by narrow pure-black breath gaps at ~36-42% and ~58-64%:
  1. First phrase (23-36%): Bright yellow-white smoothly down-sweeping then rising arched whistle fundamental ribbon between 1.5 kHz and 2.8 kHz.
  2. Second phrase (43-57%): Bright glowing arched whistle fundamental sweeping cleanly from 1.8 kHz up to 3.8 kHz and curving gently down.
  3. Third phrase (64-77%): Crisp two-part arched whistle fundamental curving smoothly between 1.2 kHz and 3.2 kHz.
- Directly above each of the three bright fundamental curves, draw crisp fainter parallel orange-to-magenta 2nd harmonic and deep-violet 3rd harmonic overtone ribbons tracing the exact same smooth frequency contour against pure #000000 black silence. Zero background noise and zero musical note symbols.

STRICT PROHIBITIONS FOR THE SPECTROGRAM AND SEAM:
NO axes, NO L-shaped border lines, NO tick marks, NO gridlines, NO baseline bar, NO horizontal border or divider line between the sprite zone and the spectrogram, NO panel dividers, NO text labels, NO frequency or time captions, NO colorbar, NO waveform line, and NO musical note icons anywhere inside the spectrogram.
```

</details>

By [@fofrAI](https://x.com/fofrAI) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-261-generate-a-sprite-sheet-and-encoded-sound-together.md) (CC-BY-4.0) · [Original post](https://x.com/fofrAI/status/2130742061485711704) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Create ornate gothic lace lettering

<img src="https://pbs.twimg.com/media/HZATh7NaIAAsnTs.jpg" alt="Create ornate gothic lace lettering" width="420">

`layers` `text-render` `transparent`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Macro of dark gothic lace with motifs of bats, thorny roses, moths, skulls and bananas woven into a dense pattern, the phrase "Nano Banana 3" formed by these motifs clustering in blackletter-like shapes. No typeface, no font, letters lopsided and hand-worked, barely legible at first glance. Fine see-through mesh, intricate detail. Transparent background, no background, isolated cutout.
```

</details>

By [@nmatares](https://x.com/nmatares) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/create-ornate-gothic-lace-lettering-u221.md) (CC-BY-4.0) · [Original post](https://x.com/nmatares/status/2130348780839215546) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Pixel engineer walk

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/d38226b0af24.gif" alt="Pixel engineer walk" width="420">

`hex-lock` `multi-ref` `transparent`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Create a high-resolution video game character rig concept sheet for a top-down 3/4 HD-2D RPG, in a hand-painted digital concept style (NOT pixel art yet). Subject: a lean, wiry late-teen repair apprentice and failed new-law student. He wears a short weathered slate-blue hooded work coat with stitched patches, brass welder goggles pushed up on his forehead, a vivid ember-orange scarf with two short trailing tails, a dark leather tool belt with brass buckle, a few pouches and a small glass vial, blue-grey trousers, scuffed brown leather boots. He carries a compact copper-jawed ratchet wrench in his right hand with a tiny warm ember glow. Expression: tired but determined. Body proportions about 5.5 heads tall. IMPORTANT RIG POSE: stand in a relaxed symmetric A-pose with arms held slightly away from the torso (about 25 degrees) and feet shoulder-width apart, so every joint and limb silhouette is clearly readable for 2D cutout rigging. Show the exact same character in four full-body views in a horizontal row, equal scale, feet on a common baseline: front view, back view, left profile, right profile. Consistent costume, prop and handedness in every view. Cool blue twilight rim light from upper-left, warm amber bounce from lower-right. Clean dark outlines, clear material separation, rich readable silhouette. Plain flat dark charcoal background (#22262b), no scenery, no labels, no text, no watermark, no extra characters. Crisp high detail.
```

</details>

By [@lagudomeze](https://github.com/lagudomeze) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-2493.md) (CC-BY-4.0) · [Original post](https://github.com/lagudomeze/ember-echo-assets) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Card and AR cutout

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/5ca3f638be8e.jpg" alt="Card and AR cutout" width="420">

`hex-lock` `multi-ref` `transparent`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Role: Art Pipeline & Asset Generation Agent for TCG project "Aether Sync (裂界共鳴)".

Context:
- Read `data/cards.json` as the single source of truth.
- Reference style images are already placed in:
  1. `assets/ref/ref_fire_dragon.jpg` (tag_id 110: 炎煌龍帝 — already copied to `assets/cards/card_110.png`)
  2. `assets/ref/ref_yin_lord.jpg` (tag_id 127: 冥夜魔王 — already copied to `assets/cards/card_127.png`)

Tasks for Stage A (Step 1 — Batch 1 Verification):
1. Verify `assets/cards/card_110.png` and `assets/cards/card_127.png` exist. Do NOT regenerate their card art.
2. Generate **Batch 1 ONLY** (`tag_id` 100 to 106, total 7 card artworks) using Nano Banana 3:
   - Strictly match the Eastern cyber-ink painterly style, black sumi-e splashes, glowing Bagua/circuit talismans, and high-contrast rim lighting of `assets/ref/ref_fire_dragon.jpg` and `assets/ref/ref_yin_lord.jpg`.
   - Combine `meta.art_style_anchor.global_style_prompt` with each card's `art_prompt` and emphasize its element HEX color from `elements`.
   - Output 4:3 landscape PNGs saved exactly to each card's `image_path` (e.g. `assets/cards/card_100.png`).
   - Strictly NO text, NO borders, NO frames, NO watermarks inside the artwork.
3. Create a local gallery preview page `tools/art_review.html` that loads `data/cards.json` and displays all 35 cards (generated vs. pending) side-by-side with element badges so I can inspect style consistency.
4. STOP after Batch 1 and wait for my visual approval before continuing.
```

</details>

By [@siuddd2020-wq](https://github.com/siuddd2020-wq) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-2475.md) (CC-BY-4.0) · [Original post](https://github.com/siuddd2020-wq/aether-sync) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Synchronize 16 Sprite Frames with Audio

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/538-27d7601a.gif" alt="Synchronize 16 Sprite Frames with Audio" width="420">

`hex-lock` `multi-ref`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Read the attached 16-frame audio spectrogram & waveform (F1–F16).Infer the sound's rhythm, pitch movement, texture, and energy purely from the image, and invent an animation in [STYLE] as a square 1:1 4x4 sprite sheet (16 equal cells, left-to-right, top-to-bottom = F1 to F16) synced frame-by-frame to every hit, sweep, swell, and silence.

Uniform solid pitch-black #000000 background, consistent centered framing across all 16 cells, no gridlines, no borders, no text or numbers.
```

</details>

By [@rikard_io](https://x.com/rikard_io) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-538-synchronize-16-sprite-frames-with-audio.md) (CC-BY-4.0) · [Original post](https://x.com/rikard_io/status/2131073812942684484) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Museum-Grade Carved Polished Marble Sculpture Transformation

<img src="../images/a2000d1aed.webp" alt="Museum-Grade Carved Polished Marble Sculpture Transformation" width="420">

`8k` `upscale` · 1:1 · 8K · 🖼️ ref

> Sculpt any uploaded subject in luminous, hand-polished Carrara marble revealing fine mineral veining, chisel craftsmanship, and soft museum gallery lighting.

<details open>
<summary><b>📋 Prompt</b></summary>

```text
A photorealistic image of an ultra-detailed sculpture of the subject in image made of shining marble. The sculpture should display smooth and reflective marble surface, emphasizing its luster and artistic craftsmanship. The design is elegant, highlighting the beauty and depth of marble. The lighting in the image should enhance the sculpture's contours and textures, creating a visually stunning and mesmerizing effect
```

</details>

By [umesh_ai](https://x.com/umesh_ai) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#carved-polished-marble-sculpture-macro) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Cyberpunk sprite walk cycle

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/475fc20999.gif" alt="Cyberpunk sprite walk cycle" width="420">

`hex-lock` `layers`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Redesign the pixel-art character in Image 1 into a brand-new original character while
preserving Image 1's EXACT pixel craftsmanship, exact virtual pixel block size, exact
head-to-body ratio, exact 1px closed dark colored outline, exact 4-tone shading style,
and exact eye rendering style.

NEW CHARACTER DESIGN:
- Role / Theme: <e.g., silver-haired cyber-alchemist girl / fiery red-robed spear warrior>.
- Hair & Accessories: <hairstyle, hair color, hairpin/hat/scarf>.
- Outfit & Palette (3-4 signature colors): <layered outfit details & boots>.
- Camera & Pose: Keep the exact same standing angle and compact silhouette as Image 1.

STRICT RULES:
- <COPY EXACT FACE BUDGET FROM TABLE BELOW>.
- 100% flat solid pure magenta (#FF00FF) background.
- ZERO ground shadow, ZERO anti-aliasing, ZERO blur, ZERO text or labels, crisp square pixel blocks.
```

</details>

By [@cayden970207](https://github.com/cayden970207) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1095.md) (CC-BY-4.0) · [Original post](https://github.com/cayden970207/nb3-pixel-character-craft) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Layer separation · 46

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/8b33780493.gif" alt="Layer separation · 46" width="420">

`layers` `transparent`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Illustrate a transparent PNG Live2D separated asset sheet for this exact cat. Match shapes colors clean smooth dark chocolate outlines and shading exactly. Redraw only listed components with hidden areas fully painted. Space apart, no overlap, no labels, no shadows, no borders.
```

</details>

By [@hAru_mAki_ch](https://x.com/hAru_mAki_ch) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-2111.md) (CC-BY-4.0) · [Original post](https://x.com/hAru_mAki_ch/status/2136424331454582817) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Multiple views · 3×3

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/1c7b43a275.jpg" alt="Multiple views · 3×3" width="420">

`hex-lock`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Reference image by filename: "front_crop.png" is the exact 2D anime character design, art style, lineart weight, shading, color palette, hairstyle, [HAT / HAIR ORNAMENTS], [EARS], and [EYES] of [CHARACTER].
Create a clean, ultra-precise 3x3 Live2D 9-axis head rotation reference sheet (3 rows by 3 columns, 9 equally sized portrait cells arranged in a strict 3x3 grid on a uniform pale lavender-grey background #E8E6EE, with NO grid lines, NO borders, NO text, NO labels, NO numbers).
The character's identity, art style, painterly anime shading, soft colored lineart, [HAIR], [HAT, with the side each ornament is on, "on viewer's left"], [EARS], [NECKWEAR], collar, and [BROOCH] MUST remain 100% identical to "front_crop.png" in all 9 views. Same [EXPRESSION OF THE FRONT VIEW] in all 9 views. Zero head tilt/roll (angleZ = 0) in every single cell. Same head scale, camera distance, and neck/shoulder anchor position across all 9 cells (the neck and shoulders stay fixed facing forward while ONLY the head rotates naturally on the neck pivot).
Strict 3x3 grid layout (exact ±30 degree yaw and ±30 degree pitch, natural appealing 2D anime face anatomy at every angle):
Top row (looking UP +30 degrees pitch):
1. Top-Left: Head turned 30 degrees to viewer's left AND tilted UP 30 degrees.
2. Top-Center: Head facing straight forward (0° yaw) AND tilted UP 30 degrees.
3. Top-Right: Head turned 30 degrees to viewer's right AND tilted UP 30 degrees.
Middle row (eye-level 0 degrees pitch):
4. Middle-Left: Head turned 30 degrees to viewer's left, level pitch (0°).
5. Middle-Center: Exact straight-on front view (0° yaw, 0° pitch), matching "front_crop.png" 1:1.
6. Middle-Right: Head turned 30 degrees to viewer's right, level pitch (0°).
Bottom row (looking DOWN -30 degrees pitch):
7. Bottom-Left: Head turned 30 degrees to viewer's left AND tilted DOWN 30 degrees.
8. Bottom-Center: Head facing straight forward (0° yaw) AND tilted DOWN 30 degrees.
9. Bottom-Right: Head turned 30 degrees to viewer's right AND tilted DOWN 30 degrees.
Critical anime facial anatomy rules (every single cell must look like a naturally hand-drawn anime character close-up):
Keep the chin small, cute, delicate, and softly rounded at all angles—NEVER stretch, flatten, or elongate the lower jaw/chin into a blocky or banana-like shape when looking up.
Keep the eyes, eyebrows, nose, and mouth cohesively anchored to the 3D facial plane with natural anime perspective foreshortening; keep the [EARS] firmly attached to the sides of the head behind the jaw/cheekbone.
Keep the neck, [NECKWEAR], and collar anchored steadily upright without twisting or stretching sideways.
Keep the bangs, side curls, back hair, and [HAT] wrapping naturally in 3D around the cranium at every 30-degree angle.
```

</details>

By [@144151](https://github.com/144151) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-2012.md) (CC-BY-4.0) · [Original post](https://github.com/144151/nine-faces) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Six-layer side scroller

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/b87e51a4-013435.gif" alt="Six-layer side scroller" width="420">

`layers`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
「この絵を同じ大きさの層に分けて。空・城・森・地面・主人公・手前の草の順に、隠れた所も描き足して」
3. 6枚をCodexに渡して演出の名前で頼む
「この6枚の層でブラウザの横スクロールのゲームを作って。奥の層ほど遅く流す多重スクロールにして、地面と手前の草は継ぎ目なしで繰り返して。主人公は矢印キーで走ってスペースでジャンプ」
```

</details>

By [@UT_Codex](https://x.com/UT_Codex) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-696.md) (CC-BY-4.0) · [Original post](https://x.com/UT_Codex/status/2131405124535013435) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Ukiyoe Sumi-e Holographic Foil Collectible Trading Card Template

<img src="../images/0214a243c4.webp" alt="Ukiyoe Sumi-e Holographic Foil Collectible Trading Card Template" width="420">

`layers` · 3:4 · 4K

> A structured collectible card recipe blending dynamic woodblock ink outlines, sumi-e elemental slashes, traditional patterned borders, and holographic foil sheen.

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Core Instruction: A Japanese Ukiyoe style collectible trading card design, vertical composition. The illustration style needs to closely mimic the visual aesthetics of "Demon Slayer", features include: ink outlines with varying thickness, traditional woodblock print color schemes, and dramatic dynamic composition.

Subject Description: The card protagonist is {Character Name} (Title: {Hashira Name/Title}), in a dynamic fighting pose, holding {Weapon Description}. The character is performing {Breathing Style Move Name}, surrounded by {Visual Effect Description} (e.g., giant flames / water dragon / whirlwind), these effects need to be presented in Traditional Japanese Sumi-e style.

Background and Material: The background needs to blend textured Holographic Foil effect, shimmering beneath the traditional ink elements.

Border: The image should have a decorative border composed of Traditional Japanese Patterns (such as Seigaiha or Asanoha). At the bottom, there is a stylized banner with "{Japanese Kanji Name}" written in ancient Japanese calligraphy.
```

</details>

By [MANISH1027512](https://x.com/MANISH1027512) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#ukiyoe-holographic-trading-card-series) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Four-frame sprint

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/9220d8b8e86c.gif" alt="Four-frame sprint" width="420">

`hex-lock`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Create ONE wide landscape sprite sheet (16:9 aspect ratio) containing exactly 8 poses of ONE high-speed forward-leaning sprint dash (torso pitched sharply forward, BOTH arms stretched straight back behind the body) of the SAME elf character from the attached reference image, arranged in a clean invisible grid of 2 rows x 4 columns, read left to right, top row first.

Reference role: The attached image (`master.png`) is the approved master still of this exact character. Reproduce the exact same compact elf adventurer about four and a half heads tall with very long uncovered pointed ears swept backward, warm golden-blonde hair in a tidy half-up tail, fair warm skin, bright amber-hazel eyes, wearing a rich forest-green adventurer robe with the hood down behind the shoulders, moss-green trim, dark-brown leather belt with a small antique-brass buckle, brown leather wrist cuffs, mid-calf split hem, dark charcoal-brown leggings, and sturdy laced chestnut-brown knee-high boots with folded cuffs and dark umber soles, unarmed. Match the attached image's exact HD 2D hand-painted cel-shaded sprite style, crisp sharp dark outlines, colours, and proportions in every single pose.

FORWARD-LEANING ARMS-BACK SPRINT POSE (critical across ALL 8 frames):
- Torso pitched sharply forward at a low, fast ~40-degree leaning dash angle facing RIGHT, chin tucked forward, sharp focused eyes locked straight RIGHT.
- BOTH arms swept STRAIGHT BACK behind the torso (elbows straight, wrists relaxed, open fingers trailing behind toward the LEFT edge; NEAR arm normal bright forest-green sleeve in front, FAR arm clearly darker olive-green sleeve slightly offset behind/higher so both arms stay clearly visible). Never bend arms forward across the chest!
- Long pointed ears, golden-blonde hair tail, and the split tail of the forest-green robe trail straight backward almost horizontally to the LEFT from running momentum.

No weapons, no effects, no motion blur, no speed lines, no dust, no wind streaks, no text, no numbers, no labels, no watermark, no signature, no UI, no grid lines, no cell borders, no separator lines, no boxes, no ground line, no ground shadow, no pink, no purple, no magenta on the character.

CRITICAL NEAR/FAR LEG ALTERNATION (do NOT repeat top row in bottom row!):
- NEAR leg (viewer's side, drawn IN FRONT of the robe hem) = NORMAL BRIGHT warm chestnut-brown boot.
- FAR leg (away side, drawn BEHIND the body/robe) = CLEARLY ONE SHADE DARKER espresso-brown boot.

Top row (poses 0-3, NEAR bright leg drives forward FIRST):
0 (row 1, col 1) - Contact (NEAR bright forward): NEAR bright leg lunges far forward to the RIGHT with heel landing low; FAR dark leg trails far straight back behind to the LEFT with toe off the ground; both arms straight back.
1 (row 1, col 2) - Down / Drive (NEAR bright planted): NEAR bright leg planted bent directly under the leaning torso bearing full weight; FAR dark leg bent tightly folded high behind; body slightly lower; both arms straight back.
2 (row 1, col 3) - Passing / Push-off (NEAR pushing back): NEAR bright leg pushes straight backward off the toe; FAR dark knee drives forward past the NEAR leg underneath the robe hem; both arms straight back.
3 (row 1, col 4) - Flight (airborne, FAR dark reaching): BOTH boots lifted completely off the ground; body at its highest point; FAR dark leg reaches far forward to the RIGHT; NEAR bright leg trails high straight back behind; both arms straight back.

Bottom row (poses 4-7, FAR dark leg drives forward FIRST — exact OPPOSITE half-cycle of top row!):
4 (row 2, col 1) - Contact (FAR dark forward): FAR dark leg lunges far forward to the RIGHT with heel landing low; NEAR bright leg trails far straight back behind to the LEFT with toe off the ground; both arms straight back.
5 (row 2, col 2) - Down / Drive (FAR dark planted): FAR dark leg planted bent directly under the leaning torso bearing full weight; NEAR bright leg bent tightly folded high behind; body slightly lower; both arms straight back.
6 (row 2, col 3) - Passing / Push-off (FAR pushing back): FAR dark leg pushes straight backward off the toe; NEAR bright knee drives forward past the FAR leg underneath the robe hem; both arms straight back.
7 (row 2, col 4) - Flight (airborne, NEAR bright reaching): BOTH boots lifted completely off the ground; body at its highest point; NEAR bright leg reaches far forward to the RIGHT; FAR dark leg trails high straight back behind; both arms straight back.

Cell containment: 8 equal invisible cells (2 rows x 4 columns). Place ONE complete character centred inside each invisible cell at identical anatomical scale and head size, keeping natural vertical run bob (contact/down lower, flight higher). Leave generous empty solid magenta margin (at least 12–15%) on EVERY side of EVERY invisible cell so no fingertips, robe tails, hair, ears, or boots ever touch or cross a cell boundary or canvas edge. Solid fully opaque pixels inside the character.

Background: pure flat solid magenta #FF00FF everywhere outside the 8 poses, no gradients, no checkerboard, no shadows.
```

</details>

By [@Kurosagiiii](https://github.com/Kurosagiiii) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-2470.md) (CC-BY-4.0) · [Original post](https://github.com/Kurosagiiii/emerald-canopy) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Noir character poses

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/a3b654ea28fe.jpg" alt="Noir character poses" width="420">

`hex-lock`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white shirt collar under heavy knee-length black wool winter overcoat with upturned collar and stark white rim highlight, hands near coat pockets, dark trousers, scuffed winter boots, three-quarter side view). Archival 35mm noir graphic-novel ink illustration in bold dip-pen black India ink (#070709) and razor-sharp white negative space, sparse copperplate diagonal crosshatching, Frank Miller Sin City and Eduardo Risso chiaroscuro style. Single isolated subject centered on solid flat pure white #FFFFFF background, no cast floor shadow, no color, no gray backdrop, no border frame, no text.
```

</details>

By [@hvndal](https://github.com/hvndal) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-2476.md) (CC-BY-4.0) · [Original post](https://github.com/hvndal/ballast-noir) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Scene concepts

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/f2f4ea805f.gif" alt="Scene concepts" width="420">

`layers`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
This is a screenshot from my game. Show me the exact same frame after a top-tier art and lighting overhaul.

First study the screenshot: its art style, its mood, where the light comes from, and the five things that make it look weakest. Look for flat light, plain or repeating surfaces, objects without texture or contact shadows, stiff plants, hair or cloth, effects that look like simple shapes, and backgrounds that compete with the characters. Then rebuild the frame and fix exactly those things. The difference must be obvious at first glance. A filter, more contrast or a light retouch is not enough.

KEEP EXACTLY THE SAME
- Camera position, angle, framing and crop.
- Every character: place, size, pose, face, hair style, costume, equipment and main colors.
- The layout of the world: buildings, trees, props, paths and light sources.
- The interface, if there is one: every icon, bar, number and word. If there is none, do not add one.
- The art style. Stylized stays stylized, pixel art stays pixel art with the same pixel size, realistic stays realistic.
- Do not add or remove characters, buildings or important objects. No new text, logo or border.

IMPROVE
- Light: one clear main light that fits the scene, soft fill, real contact shadows, a fine rim of light on the characters. Lamps, fires and glowing things light what is near them.
- Focus: the player and the most important target stand out at first glance.
- Materials: metal, cloth, skin, wood, stone and water each look clearly different, with believable wear and fine detail.
- Ground: real depth and variation, natural transitions, no visible tiling.
- Plants, hair and cloth: natural shapes with fine, irregular edges.
- Air and distance: soft layers of depth, the background calmer than the foreground.
- Effects: thin, precise and lit like part of the scene. They never hide the action.
- Color: a controlled palette that strengthens the mood the scene already has.

RESULT
One sharp frame that looks like the same game running in real time with a much better art team. Not a painting, not a photograph, not a poster.
```

</details>

By [@majidmanzarpour](https://x.com/majidmanzarpour) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-2329.md) (CC-BY-4.0) · [Original post](https://x.com/majidmanzarpour/status/2136708208836460749) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Search-grounded Arsenal Champions League graphic

<img src="../images/7e748b1f93.webp" alt="Search-grounded Arsenal Champions League graphic" width="420">

`search-grounding`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Make a simple but stylish graphic of last night's Arsenal game in the Champion's League
```

</details>

By [Google (Gemini API docs — Nano Banana image generation)](https://ai.google.dev/gemini-api/docs/image-generation#grounding-with-search) · Source [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts#g-56) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Paper plane over Andean rooftops

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/2fd721984b.jpg" alt="Paper plane over Andean rooftops" width="420">

`transparent`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Separa este paisaje con Nano Banana 3 en cinco capas para un juego 2D. De atrás hacia delante: cielo con sol y nubes, cordillera lejana, colinas cercanas, pueblo con cúpulas y tejados del primer plano. Entrega cinco PNG independientes alineados, con el mismo lienzo 16:9. Fondo completo y transparencia real en las demás capas. Rellena lo que estaba tapado. Sin collage, sin texto y sin cambiar el estilo.
```

</details>

By [@dbanegasl](https://github.com/dbanegasl) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1096.md) (CC-BY-4.0) · [Original post](https://github.com/dbanegasl/banegasdev-viento-de-papel) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 27 prompts and a wind chime demo

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/9e34403cea.gif" alt="27 prompts and a wind chime demo" width="420">

`transparent`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
请编辑第一张附件中的立绘局部，用于 Live2D 分层。保持这张裁片的画幅比例、原位置、大小和四周留白，不重新居中、不镜像、不放大铺满。若有第二张图，只用它辨认部位和遮挡。

只取【画面侧、部件名、起止位置】。以【两个能复核的边界特征】确认目标，保留其间所有原有线条、留空和渐变。只在【被哪片遮住的边】延续【需要露出的长度或范围】，隐藏边不新加描边。去除【容易混入的邻件】。

保留原图可见部分的线宽、颜色和光向，只补必要的隐藏边。只输出这一个部件，其他区域透明，优先 RGBA PNG。若无法输出透明通道，则用与目标颜色明显不同的均匀纯色底，不画棋盘格、文字、位置标记或阴影背景。
```

</details>

By [@Suciko](https://github.com/Suciko) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1552.md) (CC-BY-4.0) · [Original post](https://github.com/Suciko/live2d-motion-workflow) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Underwater shop UI kit

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/7e0937d9a0.gif" alt="Underwater shop UI kit" width="420">

`hex-lock`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Tideglass, an original premium marine fantasy RPG UI kit sprite source sheet, 4:3 landscape. Luxurious polished painterly volume with sharply inked cel-shaded shadows and enamel gradient highlights, light from upper left, antique sculpted gold, deep midnight navy and luminous cyan turquoise enamel, pearly cream seashells, subtle art nouveau wave scrolls. STRAIGHT FRONT VIEW. Flat uniform bright pure chromakey green #00FF00 background. No green inside art. No shadow on background. Six separate objects with wide empty green gutters all around. No overlaps, nothing cut off, no writing, no letters, no numbers, no diagrams.
TOP HALF: a single horizontally centered large wide dark navy opaque filled rectangular dialog panel with straight fine polished double gold rails and four ornate corner caps of pearl gold sculpted curling sea foam. ONLY corners embellished. All four sides perfectly straight and uniform all the way between corners for nine-slice. Panel interior completely blank solid midnight blue, smooth subtle gradient only. No motifs, no texture, no symbols, no highlights in center, NO ornament in middle of sides.
MIDDLE ROW: one long horizontal pill-shaped rectangular bright turquoise enamel fantasy action button with gold trim. Only its left and right ends have ornate gold filigree and elegant sculpted white pearls. Entire center 65% should be PERFECTLY horizontally uniform from left to right, including straight horizontal gold rails and vertical teal gradient fill, no glare spot, no decoration. Next to button on right is a separate square inventory slot, empty dark blue center, beveled gold rim and rounded chamfer corners.
BOTTOM ROW: three large separate item icons evenly spaced on green, no frames, high detail. Left luminous giant pearl in an open scallop shell, middle rose-pink spiral conch shell, right a nautical golden compass with red and blue needle.
```

</details>

By [@ulgerang](https://github.com/ulgerang) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1433.md) (CC-BY-4.0) · [Original post](https://github.com/Eulji-Lab/ui-material-forge) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Face layers

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/9e1d5aa00a.jpg" alt="Face layers" width="420">

`layers`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
パーツの位置はそのまま、隠れていたところだけ描き足して
```

</details>

By [@FushimiAiko](https://x.com/FushimiAiko) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1746.md) (CC-BY-4.0) · [Original post](https://x.com/FushimiAiko/status/2135216256030777684) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Three cat sprites guide a story cover

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/e2cb06fe56.jpg" alt="Three cat sprites guide a story cover" width="420">

`svg`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Create one image: hi-bit 16-bit pixel art character sprite of KAIRI, a chubby blonde British Shorthair cat, cream-gold fur, very round head, chubby cheeks, small round ears, big warm copper-amber eyes, tiny pink nose, coral-pink collar with gold star tag. She sits upright, one paw raised holding a golden feather duster, tail curled around her paws, happy closed-mouth smile. Crisp visible pixels, rich 32-colour retro palette, 3-tone shading with dithering, stepped deep-plum outline, 16-bit console RPG sprite style, clean readable silhouette. Single cat only, centered, isolated on a solid flat pale cream background. No text, no watermark, no border, no extra cats, no smooth vector, no 3D render.
```

</details>

By [@kevinwithay](https://github.com/kevinwithay) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1675.md) (CC-BY-4.0) · [Original post](https://github.com/kevinwithay/cat-chaos-cleanup) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Layer separation · PNG

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/ccd3a196d5.gif" alt="Layer separation · PNG" width="420">

`layers`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
頭と髪を全部外した体を1枚で返して 首は のりしろを長めに取って あごがあった所より上まで描いて 髪に隠れていた えりと肩も描いて
```

</details>

By [@gemini_ut_lab](https://x.com/gemini_ut_lab) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-2114.md) (CC-BY-4.0) · [Original post](https://x.com/gemini_ut_lab/status/2136272499176607992) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Point-and-click adventure game background

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-10/2130805762167644368/image-1.jpg" alt="Point-and-click adventure game background" width="420">

`multi-ref`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
A background in the style of a classic point-and-click adventure game like Indiana Jones and the Fate of Atlantis. Background only, no people or text. Pixel-perfect retro pixel art.
```

</details>

By [@javilopen](https://x.com/javilopen) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-395-point-and-click-adventure-game-background.md) (CC-BY-4.0) · [Original post](https://x.com/javilopen/status/2130805762167644368) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Layer separation · 6

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/368587d6b0.jpg" alt="Layer separation · 6" width="420">

`layers`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
この絵の、頭巾だけを描いてください。それ以外は透明。元の輪郭からはみ出さないで
```

</details>

By [@gembashift_jp](https://x.com/gembashift_jp) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1905.md) (CC-BY-4.0) · [Original post](https://x.com/gembashift_jp/status/2135568863207276831) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Bug cast for Game Planet

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/d8df86a549.gif" alt="Bug cast for Game Planet" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Tıkır adında küçük, tombul bir retro robot, tam boy, karşıdan, tam ortada. Kafası eski tüplü bir televizyon; ekranında hamurdan iki yuvarlak göz ve küçük bir gülümseme. Tepesinde ucu sarı toplu tek anten. Mavi gövde, kırmızı kollar, kısa kalın bacaklar, göğsünde kırmızı düğmeli küçük bir oyun kolu. Düz, simsiyah arka plan, yumuşak tek gölge. Yazı, harf, rakam olmasın. Oyun hamurundan stop motion sahne; parmak izi dokusu, canlı kırmızı, sarı, mavi, düz stüdyo ışığı.
```

</details>

By [@keremkilic5-eng](https://github.com/keremkilic5-eng) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1438.md) (CC-BY-4.0) · [Original post](https://github.com/keremkilic5-eng/proje) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Webcam tracking in WebGL2

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/9f4e7cbd-839045.gif" alt="Webcam tracking in WebGL2" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
用 /nb3-live2d-character-creator 把这个角色拆解打包成 Live2D 角色包，角色 ID：My-Char
```

</details>

By [@vonzoxo](https://x.com/vonzoxo) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-691.md) (CC-BY-4.0) · [Original post](https://x.com/vonzoxo/status/2131402320407839045) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### The Corridor

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/77eb560d20.gif" alt="The Corridor" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Create another background for the same game, different location. Use reference for precise orthographic
composition and hand-inked gritty Korean noir graphic novel art style only. Replace the entire wall with a
tiny Korean late night street noodle diner, warm amber lanterns hanging in row, a long open window and counter
with wooden stools and steam, empty narrow kitchen with pots and pans behind it, hand-painted menu boards,
wood slats, green curtains. Strong yellow amber lights. No people. Atmospheric dark inky shadows, pools of
illumination, grime, fine scratchy black pen line work and printed texture. A flat perpendicular elevation
drawing, all horizontal lines exactly parallel. Only a side wall from baseboard exactly at the very bottom
edge to the pipes overhead at the top edge. NO floor NO ceiling NO depth perspective. Architectural height
3.6m x width 9m. No characters, no people, no figures, no foreground, no UI. No border. Fill the entire
panorama.
```

</details>

By [@joeychilson](https://x.com/joeychilson) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1230.md) (CC-BY-4.0) · [Original post](https://x.com/joeychilson/status/2132712416098029935) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Seamless 12-second loop

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/8e7a1ad5-074517.gif" alt="Seamless 12-second loop" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
ループアニメーションを作成するために、sample.png から Nano Banana 3 でパーツ分けを行ってください。
```

</details>

By [@makeryinc](https://x.com/makeryinc) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-710.md) (CC-BY-4.0) · [Original post](https://x.com/makeryinc/status/2131618364045074517) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Eight-second blink loop

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/8af747f4ce.gif" alt="Eight-second blink loop" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
将这张原画拆分为适合 Live2D 动画制作的独立透明 PNG 图层，包括头发、五官、瞳孔、眼睑、嘴巴、身体、服饰、饰品和背景。补全遮挡区域，保持原画风格、尺寸及坐标一致。
```

</details>

By [@TqMiracle18260](https://x.com/TqMiracle18260) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1104.md) (CC-BY-4.0) · [Original post](https://x.com/TqMiracle18260/status/2132358980676579839) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Parameterized Fantasy RPG Character Status Screen UI Template

<img src="../images/67fc9903ee.webp" alt="Parameterized Fantasy RPG Character Status Screen UI Template" width="420">

9:16 · 4K · 🖼️ ref

> Transform any uploaded character into a polished side-by-side RPG status screen pairing restyled fantasy costume art with structured stats, skills, and icon bars.

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Use the character in the original image to create a character status screen for an RPG game.
Keep the character design and style from the original image, but change the costume to one from a fantasy RPG. Also, change the pose to suit the situation.
Display the character from the original image and the status screen side by side.
The status screen will list various parameters, skills, icons, etc.
The background should be a fantasy background that matches the style of the original image.
The status screen should be rich and stylish, like a game from 2025.
```

</details>

By [AI_Kei75](https://x.com/AI_Kei75) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#rpg-character-status-ui-card-template) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Paint a Maze Solution into the Game Map

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/535-f31defde.gif" alt="Paint a Maze Solution into the Game Map" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
これは迷路を色のマスで表した地図です。マスの色の意味は右の凡例のとおりです。この迷路を解いて、スタートからゴールまでの正解の道を黄色で塗って。壁（岩）のマスは変えず、マス目の位置と大きさもそのままにしてください。
```

</details>

By [@KanaWorks_AI](https://x.com/KanaWorks_AI) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-535-paint-a-maze-solution-into-the-game-map.md) (CC-BY-4.0) · [Original post](https://x.com/KanaWorks_AI/status/2131181395120972225) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Starship archive

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/6cdbb386da65.jpg" alt="Starship archive" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
The great archive of a starship, wide panorama: towering curved shelves of books, tapes and glass data-cards, brass ladders, a huge broken orrery hanging from the vault, sheets of paper frozen in mid-air. Palette: deep crimson, dusty rose, old brass, warm cream lamp light.
```

</details>

By [@mkorpela](https://github.com/mkorpela) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-2480.md) (CC-BY-4.0) · [Original post](https://github.com/mkorpela/kipina) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Idle poses · 2×2

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/2d20586046.gif" alt="Idle poses · 2×2" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Draw ONE sheet with FOUR full-body idle poses in a 2x2 grid. Feet planted in the same place, all four at the same scale. Only head, eyes, mouth, arms, hands, ears and tail change.
```

</details>

By [@hAru_mAki_ch](https://x.com/hAru_mAki_ch) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-2395.md) (CC-BY-4.0) · [Original post](https://x.com/hAru_mAki_ch/status/2136967891014894021) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Kirie keeps character parts on one canvas

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/c1a0f6d584.gif" alt="Kirie keeps character parts on one canvas" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
CANVAS LOCK. The attached picture is the finished master drawing. Return the same canvas: same size, same framing, same scale, every line of the kept part at exactly the same pixel position as in the attached picture. Do not move, rescale, recentre, crop or restyle anything.
```

</details>

By [@Francesco149](https://github.com/Francesco149) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1668.md) (CC-BY-4.0) · [Original post](https://github.com/Francesco149/kirie) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Split a Live2D Character into 34 Parts by Region

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/509-5736853d.gif" alt="Split a Live2D Character into 34 Parts by Region" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
この絵を同じ大きさの層に分けて。位置と画風はそのままで、重ねると元の絵に戻るように
・白目だけ
・黒目だけ（まぶたに隠れた所も描き足して丸く）
・上まつ毛だけ
・下まつ毛だけ
・眉だけ
```

</details>

By [@videoai_otaku](https://x.com/videoai_otaku) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-509-split-a-live2d-character-into-34-parts-by-region.md) (CC-BY-4.0) · [Original post](https://x.com/videoai_otaku/status/2131314503178735800) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Four factory views

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/84ebab959a4d.jpg" alt="Four factory views" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Create a sprite sheet showing one single aluminium works from four sides for a realistic railway strategy game. Arrange the four views in two columns and two rows, with wide empty space around each one, all at exactly the same scale.

In every view it is the same 1930s aluminium works: a tall blue-painted corrugated steel hall on short steel columns, with a long roof ridge vent and streaks of weathering. The aluminium works is turned by exactly 90 degrees from one view to the next, always seen corner-on so that two sides are visible.

The camera is a telephoto lens looking down from 30 degrees above the horizon, identical in all four views, with parallel lines staying parallel. Warm late-afternoon sunlight comes from the upper right of the picture in every view. Ultra-detailed, photorealistic rendering with crisp corrugated steel and weathering. The aluminium works stands alone as an isolated cut-out object that ends cleanly at the foot of its walls.
```

</details>

By [@wwwksetz-web](https://github.com/wwwksetz-web) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-2474.md) (CC-BY-4.0) · [Original post](https://github.com/wwwksetz-web/rrt2-modern) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Furnish a mushroom cottage with stickers

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/9e60d20723.jpg" alt="Furnish a mushroom cottage with stickers" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Illustrate the empty interior of a cozy cottage carved inside a giant mushroom, drawn as a full-page storybook scene, landscape 4:3. Gentle front-facing view with slight perspective: curved warm honey-wood walls that bow outward like the inside of a barrel, visible curved ceiling beams meeting under the mushroom cap's gills at the very top, a large round window with a wooden frame on the back wall showing a soft green forest with a pale sky, golden sunbeams falling diagonally across the room, a wide wooden plank floor taking the lower third with warm light patches, a small arched wooden door set into the back wall at the far left, tiny colorful mushrooms and ferns sprouting in unexpected places (a few in the corners, along the baseboard, one growing from a beam), a little moss and ivy, a few glowing dust motes. The room is COMPLETELY EMPTY of furniture, rugs, lamps, characters, pictures and objects: lots of open wall and open floor space to place stickers. Rich but uncluttered, cohesive, full-bleed to the edges, no frame, no border.
```

</details>

By [@bjartelund](https://github.com/bjartelund) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1720.md) (CC-BY-4.0) · [Original post](https://github.com/bjartelund/little-rooms) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Sprite sheet: 3x3 jumping animation grid

<img src="../images/fbf61d401d.webp" alt="Sprite sheet: 3x3 jumping animation grid" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Sprite sheet of a jumping illustration, 3x3 grid, white background, sequence,
frame-by-frame animation, square aspect ratio.
```

</details>

By [Google (Google Gemini cookbook — Get Started with Nano Banana)](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) · Source [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts#g-81) (Apache-2.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Eyes lead the turn

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/0aa90958c2.gif" alt="Eyes lead the turn" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
在原有 Live2D 风格动画基础上，进一步提升角色的立体感与生命感。

加入侧头回眸、眼神先行、轻微挑眉、低头抬头、身体前倾、微笑露出虎牙、单眼 Wink 和自然收回视线等连贯动作。

采用伪 3D 面部透视变形，独立控制五官深度、头颈肩联动、发丝及饰品的物理惯性，增加动态投影、呼吸起伏和镜头景深变化。

严格避免纸片感、机械运动、五官变形及图层穿模。动作细腻克制，追求米哈游高品质动态立绘的观感。

纯代码实现，保留原画细节，导出 8 秒、1080p、60fps 无缝循环 MP4。
```

</details>

By [@TqMiracle18260](https://x.com/TqMiracle18260) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1207.md) (CC-BY-4.0) · [Original post](https://x.com/TqMiracle18260/status/2132664866100170904) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Convert a map pin into an isometric landmark

<img src="https://pbs.twimg.com/media/HZDmWm-bIAABz_D.jpg" alt="Convert a map pin into an isometric landmark" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
この場所を使って、ランドマークをアイソメトリック画像（建物のみ）にし、ゲーム『Theme Park』のスタイルで作成してください。
```

</details>

By [@tetumemo](https://x.com/tetumemo) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/convert-a-map-pin-into-an-isometric-landmark-c063.md) (CC-BY-4.0) · [Original post](https://x.com/tetumemo/status/2130457122223837379) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Isometric landmark in retro game style

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Take this location and make the landmark an isometric image (building only), in retro game style.
```

</details>

By [Google (Google Gemini cookbook — Get Started with Nano Banana)](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) · Source [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts#g-90) (Apache-2.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Search-grounded isometric pixel art of Tokyo Skytree

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Search the web for the Tokyo Skytree observation deck and surrounding riverfront,
then generate an isometric detailed pixel art illustration of the landmark.
```

</details>

By [Google (Google Gemini cookbook — Get Started with Nano Banana)](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) · Source [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts#g-91) (Apache-2.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

## More cases (link to original)

_These sources do not license prompt text for redistribution, so we only list the case and link to the original._

| Case | Author | About | Links |
|---|---|---|---|
| SNES-style pixel village brought to life as a game | [@lucianlamp](https://x.com/lucianlamp) | Game assets & Live2D case - see the original for the full prompt. | [Original post](https://x.com/lucianlamp/status/2132212525165064536) · [evalcases](https://github.com/evalcases/awesome-nano-banana-3-cases/blob/main/cases/snes-pixel-village-game-engine.md) |
| Pokémon HG/SS-style overworld tileset / sprite sheet | [u/Reasonable_Tea_1229 (image); prompt by commenter u/maxneuds](https://www.reddit.com/user/Reasonable_Tea_1229) | Game assets & Live2D case - see the original for the full prompt. | [Original post](https://www.reddit.com/r/GeminiAI/comments/1yg3ixx/nano_banana_3_seems_great/) · [GPTProto](https://github.com/GPTProto/awesome-nano-banana-3-prompts#case-70) |
| Hand-Drawn Pixel Game Town with Library and Cafe | [@Cayden970207](https://x.com/Cayden970207) | Game assets & Live2D case - see the original for the full prompt. | [Original post](https://x.com/Cayden970207/status/2132920340397560053) · [evalcases](https://github.com/evalcases/awesome-nano-banana-3-cases/blob/main/cases/hand-drawn-pixel-game-town-with-library-and-cafe.md) |
