# Awesome Nano Banana 3 提示词大全

[English](README.md) · **简体中文**

[![Cases](https://img.shields.io/badge/cases-601-FACC15)](data/prompts.json) [![Sync](https://github.com/xianyu110/awesome-nano-banana-3-prompts/actions/workflows/sync.yml/badge.svg)](https://github.com/xianyu110/awesome-nano-banana-3-prompts/actions/workflows/sync.yml) [![Model](https://img.shields.io/badge/model-gemini--nano--banana--3-4285F4)](https://norcanvas.com) [![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

收录 **Nano Banana 3**（Google `gemini-nano-banana-3`，2026-12-08 发布）最好用的提示词和案例。把 GitHub 上各家公开的 NB3 提示词库合在一起，去重、分类、标明出处，集各家之所长。GitHub Action 每天自动拉取各家的新案例。

> 🍌 **任何一条提示词都可以直接在 [Nor Canvas](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts) 里试** - 内置 Nano Banana 3 的 AI 无限画布，支持 1K-8K、图层拆分、透明 PNG。更多 3700+ 条提示词见 [Nor Canvas 提示词库](https://norcanvas.com/zh/prompts?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)。

_共 601 个案例 · 366 个含完整提示词 · 16 个来源 · 更新于 2026-12-11_

## Nano Banana 3 有哪些新能力

- **图层拆分**：把一张图拆成 3-6 个对齐图层（背景、主体、文字），被遮挡的背景自动补全（`gemini-nano-banana-3-layers`）。
- **原生透明 PNG**：真正的 Alpha 通道，适合贴纸、图标和抠图（`gemini-nano-banana-3-transparent`）。
- **可编辑 SVG、文字可改**：输出分层矢量图，文字仍是文字。
- **HEX 色值和字体名**：按品牌色号和字体精准改色、排版。
- **精准编辑**：蒙版、点选编辑，「只改 X，其余不动」，周围像素保持不变。
- **多图参考一致性**：角色和产品在不同场景里保持一致。
- **深度图 / 法线图与重打光**：可用于 3D、视差和重打光。
- **原生 1K / 2K / 4K，最高 8K**（超分）；可选搜索增强和思考等级。

## 分类导航

| 分类 | 案例数 |
|---|---|
| [🧩 图层拆分](categories/layers.zh.md) | 74 |
| [🫧 透明 PNG 与贴纸](categories/transparent.zh.md) | 46 |
| [🔤 可编辑 SVG、字体与 HEX 配色](categories/svg-typography.zh.md) | 65 |
| [🎯 精准编辑与蒙版](categories/editing.zh.md) | 96 |
| [🧑‍🎨 角色与多图一致性](categories/character.zh.md) | 30 |
| [🖼️ 海报与版式](categories/posters.zh.md) | 30 |
| [🛍️ 产品与电商](categories/product.zh.md) | 31 |
| [📊 信息图、UI 与图解](categories/infographics-ui.zh.md) | 41 |
| [📷 摄影与人像](categories/photography.zh.md) | 81 |
| [🧊 3D、等距与插画](categories/illustration-3d.zh.md) | 25 |
| [🎮 游戏素材与 Live2D](categories/game-assets.zh.md) | 12 |
| [💬 漫画与分镜](categories/comics.zh.md) | 34 |
| [🔭 8K 与超分](categories/upscale-8k.zh.md) | 8 |
| [✨ 更多案例](categories/other.zh.md) | 28 |

## 精选案例

### 透明底像素精灵帧 + 同步声谱图

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-10/2130742061485711704/gallery.gif" alt="透明底像素精灵帧 + 同步声谱图" width="420">

`HEX 锁色` `图层` `蒙版` `多图参考` `文字渲染` `透明`

<details>
<summary><b>📋 提示词</b></summary>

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

作者 [@fofrAI](https://x.com/fofrAI) · 来源 [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-261-generate-a-sprite-sheet-and-encoded-sound-together.md) (CC-BY-4.0) · [原帖](https://x.com/fofrAI/status/2130742061485711704) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 支持多语言直改的 SaaS 信息图卡片

<img src="images/0292b2c971.webp" alt="支持多语言直改的 SaaS 信息图卡片" width="420">

`HEX 锁色` `图层` `SVG` `透明` · 16:9 · SVG

> 生成三栏对比型矢量信息图，市场团队无需重新生图，直接编辑 SVG 文本节点即可秒切英文、中文、日文版本。

<details>
<summary><b>📋 提示词</b></summary>

```text
Design a clean vector SVG 3-step workflow infographic with editable live text and grouped <g> sections. Canvas background #F8FAFC. Top title: 'From Prompt to Production in 3 Steps' in bold geometric sans-serif (#0F172A). Three equal rounded cards side by side with numbered circular badges (#4F46E5): Step 01 'Generate Layered Art', Step 02 'Lock Brand HEX & Fonts', Step 03 'Export SVG & RGBA PNG'. Include a minimal flat vector icon above each step title and clean 2-line body text below. Strictly flat vector fills, no raster textures, balanced padding for easy text localization.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/live-text-svg.json#svg-multilingual-infographic-card) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Compare macro views of an openworked watch

<img src="https://pbs.twimg.com/media/HZCfp9yXkAAjDET.jpg" alt="Compare macro views of an openworked watch" width="420">

`8K` `图层` `文字渲染` `透明`

<details>
<summary><b>📋 提示词</b></summary>

```text
{
  "prompt_type": "photorealistic_luxury_watch_macro",
  "subject": {
    "primary_object": "Audemars Piguet Royal Oak Openworked (Skeleton) stainless steel luxury wristwatch",
    "orientation": "Tilted slightly counterclockwise (approximately 10-15 degrees), held upright in a vertical portrait orientation",
    "condition": "Pristine, mint condition with crisp brushed metal grain and mirror-polished chamfers"
  },
  "watch_details": {
    "case": {
      "material": "Stainless steel",
      "shape": "Iconic octagonal Royal Oak case with angular, integrated lugs",
      "finish": "Vertical satin-brushed flat surfaces paired with mirror-polished beveled edges (chamfers) reflecting dark and bright highlights",
      "crown": "Hexagonal stainless steel crown positioned at 3 o'clock, featuring brushed and polished facets"
    },
    "bezel": {
      "shape": "Flat octagonal bezel",
      "finish": "Fine vertical satin-brushed top surface with a sharp, mirror-polished sloped outer bevel",
      "screws": "8 hexagonal slotted screws recessed symmetrically around the bezel, each slot precisely aligned tangentially to the circular dial opening"
    },
    "dial_and_movement": {
      "style": "Fully openworked (skeletonized) mechanical movement with deep three-dimensional layering",
      "bridges_and_plates": "Intricately hand-finished, rhodium-toned silver-grey openworked bridges with polished beveled edges, circular graining, and fine cutouts",
      "gears_and_components": "Exposed brass and gold-toned gear trains visible beneath the silver bridges (most prominent around 7 to 8 o'clock and 10 to 11 o'clock), visible balance wheel/escapement details, and tiny metallic screws",
      "jewels": "Multiple vibrant magenta-red ruby pivot jewels visible at key mechanical junctions (notably near 7:30, 10:30, and 1:30)",
      "chapter_ring": "Dark anthracite-grey metallic outer minute track ring with crisp white minute hash marks",
      "hour_markers": "Applied polished white gold baton hour markers with luminous inserts around the outer ring",
      "typography": {
        "top_arc": "'AUDEMARS PIGUET' printed in crisp, curved white serif capital letters at 12 o'clock on the dark chapter ring",
        "bottom_arc": "'SWISS MADE' printed in tiny white capital letters flanking the 6 o'clock position"
      },
      "hands": {
        "style": "Two-hand Royal Oak baton-style hour and minute hands in polished metal with central white luminescent strips",
        "time_displayed": "Approximately 10:10 (hour hand pointing toward 10, minute hand pointing toward 2)"
      },
      "crystal": "Flat, anti-reflective sapphire crystal with ultra-clear visibility into the movement and minimal subtle glare"
    },
    "bracelet": {
      "type": "Integrated stainless steel Royal Oak tapering link bracelet",
      "finish": "Horizontal satin-brushed main links with mirror-polished bevels and mirror-polished intermediate connecting links (studs) that catch bright white highlights and dark contrasting reflections"
    }
  },
  "hand_and_glove": {
    "pose": "A left hand entering from the left side of the frame, holding the watch delicately between the index finger (positioned behind the upper bracelet links) and the thumb (curled underneath the lower-left case and bracelet), with the middle finger partially visible curled behind the watch case",
    "glove": {
      "type": "Fitted matte black microfiber/cotton watchmaker's handling glove",
      "texture": "Fine visible fabric weave, natural creases and folds around the knuckles and palm, and subtle stitched seams running along the edges of the fingers"
    }
  },
  "background": {
    "surface": "Light, natural beige-tan wooden tabletop or surface with soft, subtle wood grain running diagonally from bottom-left to top-right",
    "blur": "Heavily softened with creamy, shallow depth-of-field bokeh so the background remains unobtrusive and neutral"
  },
  "composition_and_framing": {
    "aspect_ratio": "3:4 vertical portrait",
    "framing": "Tight close-up product shot; the watch sits slightly right of center, filling roughly 60% of the vertical frame, balanced by the black-gloved hand on the left",
    "angle": "Slightly angled top-down perspective, almost straight-on to the watch face"
  },
  "lighting_and_atmosphere": {
    "lighting_type": "Soft, diffused natural daylight from the upper-left and front",
    "reflections": "Clean, bright specular highlights across the brushed steel and polished bracelet studs; deep, high-contrast dark reflections in the polished bezel bevels",
    "shadows": "Soft, natural micro-shadows within the layered openworked movement and beneath the watch against the gloved fingers"
  },
  "camera_and_photography_style": {
    "style": "Authentic, unretouched luxury horology photography (watch collector / boutique showcase aesthetic)",
    "lens": "Macro lens (equivalent to 85mm–100mm) at a wide aperture (f/2.8–f/4)",
    "focus": "Tack-sharp focus on the skeletonized dial, hands, and octagonal bezel, with gentle optical falloff toward the far ends of the bracelet and complete blur on the background",
    "color_palette": "Cool metallic silvers, charcoal greys, and matte black contrasted against warm neutral beige wood tones and subtle accents of gold gears and ruby red jewels",
    "quality": "8k resolution, ultra-detailed micro-textures, natural filmic grain, no artificial HDR or CGI sheen"
  }
}
```

</details>

作者 [@maxxmalist](https://x.com/maxxmalist) · 来源 [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/compare-macro-views-of-an-openworked-watch-u106.md) (CC-BY-4.0) · [原帖](https://x.com/maxxmalist/status/2130378622100009461) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 巨型城市名地标融合扁平矢量旅行海报

<img src="images/421a5610c2.webp" alt="巨型城市名地标融合扁平矢量旅行海报" width="420">

`8K` `HEX 锁色` `SVG` `文字渲染` · 3:4 · 4K

> 让大号粗体无衬线城市名本身成为构图骨架，将当地地标建筑、桥梁、街车与文化符号自然穿插于字母内外。

<details>
<summary><b>📋 提示词</b></summary>

```text
Create a clean, modern typographic travel poster where the city name itself becomes the composition. Render the city name in large, bold, uppercase sans-serif letters spanning the width of the artwork. Seamlessly integrate the city's most iconic landmarks, architecture, monuments, streets, transportation, cultural symbols, cafés, bridges, parks, skylines, sculptures, waterfronts, historic buildings, and local details into, around, and inside the letters. Let landmarks naturally interact with the typography while preserving legibility.
Use an elegant flat vector illustration style with crisp geometric shapes, minimal detail, clean outlines, subtle shadows, and a premium editorial aesthetic. Maintain a limited color palette of deep navy, warm cream, muted red, and soft gray-blue for a timeless travel-poster look.
Add small decorative elements such as street lamps, trees, clouds, birds, benches, bicycles, fountains, trams, ferries, or other city-specific objects where appropriate. Keep generous negative space with a clean background and perfectly balanced composition.
Ensure every landmark, architectural style, vehicle, sign, and cultural element is accurate to the chosen city—avoid generic or incorrect landmarks. If desired, include a small elegant tagline beneath the city name (such as a famous nickname or slogan) in minimal typography.
Style: premium flat vector, minimalist travel poster, geometric illustration, editorial design, tourism branding, clean typography, high contrast, ultra-sharp lines, museum-quality print, modern graphic design, centered composition, scalable SVG aesthetic, 8K resolution.
```

</details>

作者 [Goodmanprotocol](https://x.com/Goodmanprotocol) · 来源 [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#city-name-landmark-typographic-poster) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 70 年代复古波普瑞士网格高密度信息海报

<img src="images/de4b54d41e.webp" alt="70 年代复古波普瑞士网格高密度信息海报" width="420">

`HEX 锁色` `图层` `SVG` `文字渲染` · 16:9 · 4K

> 以粗黑瑞士网格将暖米底色（#F5F0E6）划分为 6–7 个纯色波普功能模块，兼顾高信息密度与黑底白字警示对比。

<details>
<summary><b>📋 提示词</b></summary>

```text
[OVERALL ART STYLE]
- 1970s retro pop art and underground comic illustration style.
- Strict Swiss international grid system layout.
- Pure 2D flat vector aesthetic with subtle screen print texture.
- Uniform thick black outlines for ALL illustrations, text boxes, and grid dividers.
- ABSOLUTELY NO gradients, shading, drop shadows, or 3D effects.
- **HIGH INFORMATION DENSITY: Pack 6-7 modules into distinct grid cells.**
- Visually dense but rhythmic, leaving some colored cells with minimal/no info for breathing room.

[COLOR PALETTE - EXACT COLORS (RETRO POP)]
- Canvas/Background: Warm vintage cream/beige (#F5F0E6).
- Flat Accent Colors: Salmon pink, sky blue, mustard yellow, and mint green.
- Visual Anchors: Solid pure black (#000000) and solid pure white (#FFFFFF) blocks used strategically for extreme contrast.
- Line art & Outlines: Solid thick black.

[HEADER AREA]
- Top grid cells dedicated to headers.
- Bold, brutalist, or retro thick typography"main title".
- Clean sans-serif text"sub title".

[CONTENT MODULES LAYOUT (STRICT GRID)]
- Divide the poster into multiple square and rectangular cells using thick black lines.
- **MUST include 6-7 distinct modules per image**, each occupying its own cell or cluster of cells.
- Modular Modality: Separate text and graphics. Some cells are pure text, some are pure illustrations.
- Inverted Contrast: Crucial warnings or main categories MUST use white text on a solid black background cell.
- Use smaller, clean typography to pack more data into text-heavy cells.

[ILLUSTRATION REQUIREMENTS - CRITICAL]
Draw CUSTOM flat pop-art illustrations for each concept:
1. Product/Scenario: Quirky, simplified geometric representations of [Fill with the product and scenario].
2. Symbols: Flat abstract symbols, warning signs, keyholes, stars, arrows.
3. Faces: Vintage comic-style smiley/frowny faces for quality indicators (😊✓ 😐 ☹️✗).
4. Embellishments: Fill empty spaces within cells with simple thick-lined geometric shapes (checkerboards, diagonal lines).

[SPECIFIC GRID MODULES TO INCLUDE]
[Grid 1] - Brand Selection
- Sub-grids containing simple brand icons and names.

[Grid 2] - Specification Data
- Flat ruler or bar charts with pure pop colors and thick outlines.

[Grid 3] - Scenario Comparison
- Side-by-side cells contrasting different scenarios using colors (e.g., pink vs blue cell).

[Grid 4] - Types/Models
- Abstract flat cross-sections or profile views of products.

[Grid 5] - Tips
- List format in a light-colored cell with bold black checkmarks.

[Grid 6] - Warning Zone ⚠️ CRITICAL
- Solid BLACK background cell with pure WHITE text.
- Red/Pink cross marks (❌) for bad practices.

[Grid 7] - Summary (Optional)
- Highly structured mini-grid table.

[TYPOGRAPHY STYLE]
- Bold, highly legible sans-serif or retro display fonts.
- All text in CHINESE (except for stylistic decorative English like "WARNING" or "INFO").
- No cursive or messy handwriting; stick to structured typographic alignment.

[WHAT TO AVOID]
❌ 3D rendering, realistic details, gradients, soft shadows.
❌ Soft, thin, or sketch-like pencil lines.
❌ Free-flowing, unorganized, or floating layouts (everything MUST be anchored in a grid).
❌ Pure white background canvas.
```

</details>

作者 [2slides Community](https://github.com/2slides/awesome-nano-banana-ppt-prompts) · 来源 [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#retro-pop-swiss-grid-infographic-poster) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 可编辑云架构流程图（活文字 SVG）

<img src="images/e64f0cda9f.webp" alt="可编辑云架构流程图（活文字 SVG）" width="420">

`HEX 锁色` `图层` `SVG` `文字渲染` · 16:9 · SVG

> 直接输出带 `<g>` 模块分组与真实 `<text>` 节点的技术架构图，在 Figma 或代码编辑器中随时改节点名称，放大不失真。

<details>
<summary><b>📋 提示词</b></summary>

```text
Generate a clean modern technical architecture diagram as a layered vector SVG with editable live <text> nodes and semantic <g> groups. White background (#FFFFFF), minimalist flat Swiss-grid style. Flow left to right: 'Client App' -> 'Edge CDN' -> 'API Gateway' -> three parallel service boxes ('Auth Service', 'Image Worker', 'Billing Engine') -> 'Cloud Database' and 'Object Storage'. Use #0F172A for primary strokes and labels, #2563EB for active highlight borders, #EFF6FF for soft card fills, and clean sans-serif typography (Inter). Keep all connector arrows orthogonal with crisp arrowheads and aligned spacing.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/live-text-svg.json#svg-architecture-diagram) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 几何品牌徽章与字标组合（SVG）

<img src="images/f3b93a1155.webp" alt="几何品牌徽章与字标组合（SVG）" width="420">

`HEX 锁色` `图层` `SVG` `文字渲染` · 16:9 · SVG

> 输出矢量品牌图标与可编辑品牌名、Slogan 组合，图标与文字分层存放，导入 Illustrator / Figma 即可微调字距。

<details>
<summary><b>📋 提示词</b></summary>

```text
Create a timeless geometric brand logo lockup as a clean layered vector SVG with editable <text> elements. Left icon group (<g id='mark'>): an interlocking minimalist banana-leaf and prism monogram built from pure geometric curves in #FACC15 and #18181B. Right typography group (<g id='wordmark'>): bold modern sans-serif wordmark 'NANO STUDIO' in #18181B with smaller tracked-out subtext 'PRECISION VISUAL AI' in #71717A underneath. Pure white canvas (#FFFFFF), zero gradients or raster noise, crisp Bézier paths suitable for favicon and print.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/live-text-svg.json#svg-minimal-brand-badge) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### WPA 复古美国国家公园丝网印刷风景海报

<img src="images/fa73d5fa5e.webp" alt="WPA 复古美国国家公园丝网印刷风景海报" width="420">

`8K` `SVG` `文字渲染` `超分` · 16:9 · 8K

> 以焦橙、鼠尾草绿与海军蓝限定三色呈现壮阔山峦、空气透视层次、细腻丝网印墨肌理与复古粗体标题。

<details>
<summary><b>📋 提示词</b></summary>

```text
WPA National Park poster style, flat vector illustration, majestic mountain landscape, limited color palette of burnt orange, sage green, and navy blue, screen print texture, bold vintage typography, hazy atmospheric perspective, heroic and timeless
```

</details>

作者 [2slides Community](https://github.com/2slides/awesome-nano-banana-ppt-prompts) · 来源 [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#wpa-national-park-vintage-screenprint-poster) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 日落浮空岛奇幻世界观连续分镜与中英日三语可编辑海报

<img src="images/00dd89a9ac.webp" alt="日落浮空岛奇幻世界观连续分镜与中英日三语可编辑海报" width="420">

`图层` `多图参考` `文字渲染` · 16:9 · 2K · 🖼️ 需参考图

> 日落浮空岛奇幻世界观连续分镜海报，导出中英日三语对齐的可编辑文字层套图。

<details>
<summary><b>📋 提示词</b></summary>

```text
Create an epic painterly sunset floating sky-island fantasy landscape keyframe with warm golden atmospheric haze, cascading waterfalls, and silhouetted airships; preserve identical composition across 3 localized campaign poster variants (EN / ZH / JA) with clean editable typography layers.
```

</details>

作者 [David Revoy (CC BY 4.0)](https://www.peppercarrot.com) · 来源 [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#studio-agent-floating-island-multilang) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 创意语义融合极简字体 Logo 设计（字形即图形）

<img src="images/403fad1155.webp" alt="创意语义融合极简字体 Logo 设计（字形即图形）" width="420">

`HEX 锁色` `SVG` `文字渲染` · 1:1 · 4K

> 让单词字母本身的笔画结构直接化身为语义图形，在纯净单色背景上输出高辨识度的现代平面字标。

<details>
<summary><b>📋 提示词</b></summary>

```text
Create a typographic illustration shaped like a {OBJECT}, where the text itself forms the shape — bold and playful lettering style that fills the entire silhouette — letters adapt fluidly to the curves and contours of the object — vibrant and contrasting color palette that fits the theme — background is solid and enhances the focus on the main shape — vector-style, clean, high resolution, poster format, 1:1 aspect ratio.
```

</details>

作者 [aziz4ai](https://x.com/aziz4ai) · 来源 [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#word-as-object-editorial-typography-logo) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### KYOTO poster decomposed into 4 registered layers

<img src="images/523246d047.webp" alt="KYOTO poster decomposed into 4 registered layers" width="420">

`图层` `文字渲染` `透明` · 🖼️ 需参考图

<details>
<summary><b>📋 提示词</b></summary>

```text
Decompose this image into 4 separate full-canvas registered layers, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer): (1) the clean, fully inpainted background with all foreground subjects and text removed, (2) the vermilion torii gate isolated at its exact original position and size on a transparent background, (3) the calico cat and stone lantern isolated at their exact original position and size on a transparent background, and (4) the 'KYOTO' title lettering isolated at its exact original position and size on a transparent background.
```

</details>

作者 [Google (Gemini API docs — Nano Banana image generation)](https://ai.google.dev/gemini-api/docs/image-generation#decompose-poster-layers) · 来源 [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts#g-35) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 巨型未来感洞洞鞋商业广告大片（苹果极简 × 时尚海报）

<img src="images/56cf53f89f.webp" alt="巨型未来感洞洞鞋商业广告大片（苹果极简 × 时尚海报）" width="420">

`8K` `文字渲染` `超分` · 3:4 · 8K

> 身着米白运动休闲装的模特惬意斜倚巨型洞洞鞋，天蓝至淡紫渐变背景后嵌超大竖排标语，8K 棚拍地面镜面反射。

<details>
<summary><b>📋 提示词</b></summary>

```text
Hyper-realistic premium product advertisement: an oversized futuristic comfort clog sits on a smooth glossy reflective floor. A modern model in soft neutral-toned athleisure (off-white / beige) leans casually against the giant shoe with a relaxed, confident posture.

Backdrop: clean gradient flowing from soft sky blue into subtle lavender, with massive bold sans-serif typography reading "STEP INTO EASE" stretched vertically, partially tucked behind the subject.

Lighting: high-end studio lighting, soft highlights, gentle floor reflections, and a subtle rim light tracing the model and the product for depth.

Composition: editorial magazine layout, subject perfectly centered, generous negative space, luxury campaign mood.

Small minimal copy at the bottom: "Designed for all-day comfort. Made to move with you."

Style: ultra-clean Apple-style minimalism crossed with a fashion campaign, hyper-realistic, premium commercial photography, 8K, razor-sharp detail.
```

</details>

作者 [iamaiistudio](https://x.com/iamaiistudio) · 来源 [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#giant-futuristic-comfort-clog-campaign) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### PARIS JAZZ 2026 可编辑分层 SVG 爵士音乐节海报

<img src="images/7d80fc93c6.webp" alt="PARIS JAZZ 2026 可编辑分层 SVG 爵士音乐节海报" width="420">

`图层` `SVG` `文字渲染`

<details>
<summary><b>📋 提示词</b></summary>

```text
A minimalist mid-century modern poster for a jazz festival in Paris, bold geometric saxophone silhouette, warm terracotta, navy, and cream palette, clean title 'PARIS JAZZ 2026'.
```

</details>

作者 [Google (Gemini API docs — Nano Banana image generation)](https://ai.google.dev/gemini-api/docs/image-generation#svg-layering) · 来源 [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts#g-44) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 哥特蕾丝黑体字图案

<img src="https://pbs.twimg.com/media/HZATh7NaIAAsnTs.jpg" alt="哥特蕾丝黑体字图案" width="420">

`图层` `文字渲染` `透明`

<details>
<summary><b>📋 提示词</b></summary>

```text
Macro of dark gothic lace with motifs of bats, thorny roses, moths, skulls and bananas woven into a dense pattern, the phrase "Nano Banana 3" formed by these motifs clustering in blackletter-like shapes. No typeface, no font, letters lopsided and hand-worked, barely legible at first glance. Fine see-through mesh, intricate detail. Transparent background, no background, isolated cutout.
```

</details>

作者 [@nmatares](https://x.com/nmatares) · 来源 [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/create-ornate-gothic-lace-lettering-u221.md) (CC-BY-4.0) · [原帖](https://x.com/nmatares/status/2130348780839215546) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 5 层高端护肤品广告可编辑场景

<img src="images/8440fcfe95.webp" alt="5 层高端护肤品广告可编辑场景" width="420">

`HEX 锁色` `图层` `文字渲染` · 3:4 · 4K

> 将洞石展台、磨砂玻璃精华瓶、植物光影、水珠与品牌文案拆分为 5 层，方便设计师在不重绘产品的前提下自由替换文案或挪动瓶身。

<details>
<summary><b>📋 提示词</b></summary>

```text
Design a luxury botanical skincare campaign key visual optimized for 5-layer decomposition. Layer 1 (Background): warm sunlit travertine stone wall (#EFEAE1) with soft natural studio light. Layer 2 (Pedestal): minimalist fluted travertine plinth centered in the lower third. Layer 3 (Hero Product): a frosted amber glass dropper serum bottle with brushed gold collar standing upright on the plinth, crisp specular highlights. Layer 4 (Atmospheric Overlay): delicate eucalyptus leaf shadow cast across the top-right corner and subtle translucent water mist. Layer 5 (Typography): refined serif headline 'BOTANICA SERUM' in #1F2421 at top center with generous negative space. Ensure clean edges on the bottle and pedestal for lossless layer repositioning.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/layer-decomposition.json#layered-skincare-campaign-kit) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 复古棕褐双重曝光高定杂志时尚肖像

<img src="images/a3c76442cd.webp" alt="复古棕褐双重曝光高定杂志时尚肖像" width="420">

`图层` `蒙版` `透明` · 3:4 · 4K · 🖼️ 需参考图

> 100% 锁定上传人物面部特征，将左侧半透明特写侧颜与右侧全身酷飒站姿无缝叠合，配胶片暖棕调与右上角金色漏光。

<details>
<summary><b>📋 提示词</b></summary>

```text
A cinematic double-exposure fashion portrait featuring a woman with the uploaded face used 100% as reference, wearing stylish metallic aviator sunglasses. The composition artfully blends a large, semi-transparent close-up profile of her face on the left with her full-body figure standing confidently on the right. She wears an open, light-grey textured corduroy shirt layered over a dark grey fitted t-shirt and dark denim jeans, posing naturally with her hands in her pockets. She has long, flowing dark hair, flawless skin, elegant feminine features, and a confident, sophisticated expression.

The background is a minimalist neutral studio setting, allowing the double-exposure composition to remain the visual focus. The color grading features a sophisticated warm desaturated sepia and charcoal palette, enhanced by a soft golden-orange light-leak flare in the upper-right corner. Professional 85mm lens photography with high-contrast yet soft cinematic lighting accentuates the fabric textures, facial details, and layered portrait effect.

Ultra-realistic skin texture, luxury fashion-editorial aesthetic, premium magazine-cover quality, subtle film grain, cinematic depth, elegant shadows, refined color grading, modern retro-inspired styling, masterpiece composition, ultra-sharp focus, visually striking storytelling, high-end commercial fashion campaign look.
```

</details>

作者 [Anaya_Ai12](https://x.com/Anaya_Ai12) · 来源 [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#double-exposure-editorial-fashion-portrait) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 精准五色 HEX「工程蓝图 × 荧光标注」实验手册风 PPT

<img src="images/b3423c1cb2.webp" alt="精准五色 HEX「工程蓝图 × 荧光标注」实验手册风 PPT" width="420">

`HEX 锁色` `SVG` `文字渲染` · 16:9 · 4K

> 严格锁死 #F2F2F2 网格底、#B8D8BE 鼠尾草绿、#E91E63 警示粉、#FFF200 荧光黄与 #2D2926 炭棕细线，打造极客级高密度图解页。

<details>
<summary><b>📋 提示词</b></summary>

```text
[COLOR PALETTE - BLUEPRINT & POP LOGIC]
- BACKGROUND: Professional grayish-white or faint blueprint grid texture (#F2F2F2).
- SYSTEMIC BASE: Muted Teal/Sage Green (#B8D8BE) for major functional blocks and stable data zones.
- HIGH-ALERT ACCENT: Vibrant Fluorescent Pink (#E91E63) strictly for "Pitfalls", "Critical Warnings", or the single most important "Winner" data point.
- MARKER HIGHLIGHTS: Vivid Lemon Yellow (#FFF200) used as a translucent highlighter effect for keywords.
- LINE ART: Ultra-fine Charcoal Brown (#2D2926) for technical grids, coordinates, and hair-lines.

[LAYOUT & INFORMATION DENSITY]
- INFORMATION AS COORDINATES: Every module must have a coordinate-style label (e.g., R-20, G-02, SEC-08).
- THE "LAB MANUAL" AESTHETIC: Use a mix of microscopic details (technical drawings) and macroscopic data (large bold headers).
- HIGH DENSITY: Pack 6-7 distinct modules per image. Minimize margins; every corner should contain metadata like tiny bar codes, time stamps, or technical parameters.
- VISUAL CONTRAST: Use massive bold typography for primary headers, contrasted with tiny, ultra-crisp technical annotations (8pt look).

[ILLUSTRATION & GRAPHIC ELEMENTS]
1. TECHNICAL DIAGRAMS: Instead of cute icons, use exploded views, cross-sections with anchor points, and architectural skeletal lines.
2. COORDINATE SYSTEMS: Use vertical/horizontal rulers with precise markers (e.g., 0.5mm, 1.8mm, 45°) to show quality levels.
3. DATA BLOCKS: Use "Marker-over-Print" look—color blocks should be slightly offset from the text they highlight, creating a postmodern print feel.
4. SYMBOLS: Include cross-hair targets, mathematical symbols (Σ, Δ, ∞), and directional arrows (X/Y axis).

[SPECIFIC MODULE STRUCTURE - MUST HAVE 6-7]
- [MOD 1: BRAND ARRAY] - Reference Figure 1's grid: A 4x4 or 3x3 matrix of options, with one "Best Choice" highlighted in Fluorescent Pink.
- [MOD 2: SPECS SCALE] - A technical ruler or gauge showing "Standard" vs "Premium" with precise numerical increments.
- [MOD 3: DEEP DIVE] - A technical sketch of the product with "zoom-in" callout circles showing internal components.
- [MOD 4: SCENARIO GRID] - Comparison cards separated by fine 0.5pt hair-lines.
- [MOD 5: WARNING ZONE] - A high-contrast Pink/Black area for "Pitfalls to Avoid".
- [MOD 6: QUICK CHECK] - A small, dense summary table resembling a lab data sheet.
- [MOD 7: STATUS BAR] - A vertical or horizontal stack of information blocks like Figure 2's class schedule.

[TYPOGRAPHY]
- Headers: Bold Brutalist Chinese characters, high impact.
- Body: Professional sans-serif or crisp handwritten technical print.
- Numbers: Large, highlighted with Yellow or Blue to stand out.

[AVOID]
- ❌ NO cute/cartoonish doodles.
- ❌ NO soft pastels or generic textures.
- ❌ NO empty white space.
- ❌ NO flat vector stock icons.
```

</details>

作者 [2slides Community](https://github.com/2slides/awesome-nano-banana-ppt-prompts) · 来源 [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#blueprint-pop-logic-hex-slide-system) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 分层 SaaS 产品发布等距视觉图

<img src="images/b7411e4a58.webp" alt="分层 SaaS 产品发布等距视觉图" width="420">

`HEX 锁色` `图层` `SVG` · 16:9 · 2K

> 将深色模式 SaaS 主视觉拆分为渐变背景、悬浮 UI 卡片、玻璃质感徽章与标注层，可直接用于官网视差滚动动效。

<details>
<summary><b>📋 提示词</b></summary>

```text
Generate a modern dark-mode SaaS hero illustration structured into 4 distinct layers for web parallax animation. Layer 1 (Background): deep obsidian canvas (#0B0F19) with a soft radial indigo-cyan glow (#3B82F6 to #06B6D4) centered behind the scene. Layer 2 (Main UI Panel): sleek frosted-glass analytics dashboard card tilted slightly in isometric perspective showing clean revenue line chart and metric pills. Layer 3 (Floating Widgets): two smaller detached notification cards ('+42% Conversion', 'Live Sync Active') hovering in the foreground left and right. Layer 4 (Icon Accent): a luminous 3D glass lightning emblem in the upper right. Crisp vector-like edges, zero overlap clutter between layers.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/layer-decomposition.json#layered-saas-bento-hero) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Neuro-AI 混合认知系统科技手册信息图

<img src="images/bdb61f3b52.webp" alt="Neuro-AI 混合认知系统科技手册信息图" width="420">

`图层` `SVG` `文字渲染` · 1:1 · 4K

> 深色科技底板上呈现人脑与 AI 神经电路融合主视觉，四周环绕模块化数据面板与电光蓝/紫罗兰精细科学标注。

<details>
<summary><b>📋 提示词</b></summary>

```text
Create a premium square “neuro-AI hybrid system infographic” designed as a scientific cognitive engineering handbook page.

Visual Direction:
• 1:1 composition
• dark neutral background with glowing neural network overlays
• palette: electric blue, violet, soft white, silver
• elegant scientific typography and modular panels
• central ultra-detailed human brain + AI circuit fusion render

Main Subject:
A realistic human brain merging with AI neural networks and digital circuitry.

Include callouts:
• memory encoding system
• AI augmentation layer
• cognitive signal pathways
• emotional response mapping
• sensory integration nodes
• neural data transfer system
• learning adaptation loops

Modules:
• Brain Function Overview
• AI Enhancement Layers
• Signal Flow Diagram
• Cognitive Performance Metrics
• Human vs AI Comparison Chart
• Neural Safety Protocols
• Future Evolution Path

Style:
“neuroscience + AI engineering manual”, “high-end cognitive systems diagram”
```

</details>

作者 [YaZoraiz](https://x.com/YaZoraiz) · 来源 [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#neuro-ai-hybrid-cognitive-system-infographic) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 3x3 程序员柴犬 3D 黏土模切贴纸套组（真透明 PNG）

<img src="images/c27af85d06.webp" alt="3x3 程序员柴犬 3D 黏土模切贴纸套组（真透明 PNG）" width="420">

`多图参考` `文字渲染` `透明` · 3:4

> 一次直出 9 格形象一致的 3D 哑光黏土柴犬程序员表情贴纸，自带白色模切描边、清晰英文热词标签与原生 RGBA 真透明通道。

<details>
<summary><b>📋 提示词</b></summary>

```text
A 3x3 grid die-cut sticker sheet of nine adorable 3D matte clay developer mascot stickers featuring the same round-headed Shiba Inu wearing oversized tortoiseshell glasses and a sage-green hoodie, isolated on a completely transparent background with true alpha transparency, no solid backdrop, no checkerboard pattern, no white rectangle background. Each sticker has a crisp thick white die-cut outline and a neat bold rounded English caption below: "SHIP IT", "LGTM", "COFFEE", "BUG?!", "DEPLOY", "ON CALL", "MERGED", "BRB", "FIXED". Pixar-inspired tactile clay shader, soft studio rim lighting, clean isolated alpha edges, consistent character proportions across all 9 stickers, ultra sharp typography.
```

</details>

作者 [magiccodelab](https://github.com/magiccodelab) · 来源 [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts/blob/main/prompts/001-transparent-3d-clay-sticker-sheet.json) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 扁平活动海报 4 层智能拆解（自动无痕补全遮挡背景）

<img src="images/cbcc6c0df4.webp" alt="扁平活动海报 4 层智能拆解（自动无痕补全遮挡背景）" width="420">

`图层` `文字渲染` `透明` · 4:5 · 4K · 🖼️ 需参考图

> 将成稿海报一键拆分为纯净背景、主商品、前景装饰与标题文字 4 层，并自动补全商品和字样背后的完整背景。

<details>
<summary><b>📋 提示词</b></summary>

```text
Perform smart layer decomposition on the uploaded flattened campaign poster, separating it into 4 layers (clean background, hero product, foreground botanicals, headline typography) delivered as an aligned RGBA PNG stack with alpha mattes. Cleanly inpaint every occluded background area behind the removed product, cast shadows, and headline letters so the background plate is 100% seamless when subjects are repositioned or animated in Figma or After Effects.
```

</details>

作者 [OpenDesign Lab](https://open-design.ai) · 来源 [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#layer-decomp-campaign-poster-psd-split) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 写实美食摄影与牛皮纸袋线描插画无缝融合创意包装

<img src="images/cd6faf4a2a.webp" alt="写实美食摄影与牛皮纸袋线描插画无缝融合创意包装" width="420">

`HEX 锁色` `图层` `文字渲染` · 4:3

> 4:3 极简俯拍创意包装概念图：纸袋外露部分是酥脆掉渣的真实摄影可颂，袋内遮挡部分无缝衔接印在牛皮纸上的极简黑线轮廓插画。

<details>
<summary><b>📋 提示词</b></summary>

```text
Minimalist editorial studio flat-lay photograph on a pure matte off-white surface (#F7F5F0), 4:3 horizontal composition. A freshly baked golden-brown flaky butter croissant emerging halfway out of a sleek unbleached ivory kraft bakery paper sleeve. The exposed half of the croissant outside the paper bag is 100% hyper-realistic food photography with crisp laminated pastry layers and tiny crumbs; the concealed half inside the bag continues seamlessly as a clean minimalist black ink contour line-art illustration printed directly onto the paper sleeve, aligning perfectly edge-to-edge with the real croissant silhouette. Small refined black sans-serif typography printed in the lower-right corner of the paper bag reads "ATELIER FARINE · PARIS". The illustration stays strictly printed on the paper texture with subtle paper grain and soft directional morning window shadow, zero floating ink, witty modern luxury packaging design.
```

</details>

作者 [magiccodelab](https://github.com/magiccodelab) · 来源 [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts/blob/main/prompts/007-minimalist-packaging-lineart-blend.json) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 电商产品换景重打光（锁定原始包装文字）

<img src="images/d4b87d1d83.webp" alt="电商产品换景重打光（锁定原始包装文字）" width="420">

`深度/重打光` `HEX 锁色` `文字渲染` · 4:5 · 4K

> 将白底棚拍商品无缝迁入阳光泳池石桌场景并重新计算真实反光与投影，同时 100% 锁定瓶身原有 Logo 和小字不失真。

<details>
<summary><b>📋 提示词</b></summary>

```text
Keep the uploaded sunscreen bottle product 100% intact — preserve its exact silhouette, cap geometry, brand logo, and every line of printed label typography with zero distortion. Replace the plain white studio background with a sunlit Mediterranean limestone poolside table, soft azure water bokeh (#0284C7) in the distance, and dappled palm frond shadows. Add physically accurate warm golden-hour rim light and subtle contact shadow beneath the bottle base.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/precision-editing.json#edit-product-relight-keep-label) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 复古地图长出立体高架路：微缩移轴城市旅行海报

<img src="images/e20a92109f.webp" alt="复古地图长出立体高架路：微缩移轴城市旅行海报" width="420">

`8K` `文字渲染` `超分` · 1:1 · 8K

> 让真实车辆驶上从纸质复古地图自然隆起的蜿蜒高架桥，一路延伸向黄金时刻下的城市天际线与地标微缩景观。

<details>
<summary><b>📋 提示词</b></summary>

```text
Create a highly detailed cinematic miniature tilt-shift travel scene of [CITY NAME] featuring a realistic [VEHICLE NAME] driving along a winding elevated road that emerges naturally from a printed vintage-style city map. The road should curve dramatically toward the background skyline and landmarks of [CITY NAME], while the vehicle remains the clear focal point in the foreground.

Blend the real city seamlessly with the illustrated map surface so the road appears integrated into the map itself. Include recognizable local landmarks, waterways, architecture, vegetation, and atmosphere associated with [CITY NAME], but keep the composition clean and uncluttered.

Show large bold typography of "[CITY NAME]" printed directly on the map in the foreground. Use warm golden-hour lighting, shallow depth of field, realistic textures, cinematic shadows, aerial perspective, and photorealistic detail. The overall aesthetic should feel like a premium Instagram travel poster mixed with a miniature diorama.

Aspect ratio 1:1.
```

</details>

作者 [SimplyAnnisa](https://x.com/SimplyAnnisa) · 来源 [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#miniature-tilt-shift-city-map-diorama-poster) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

## 最新收录

### Swap the brand in a vertical film template

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-usecases-library/nano-banana-3/2026-12-10/2130669294908277159/gallery.gif" alt="Swap the brand in a vertical film template" width="420">

<details>
<summary><b>📋 提示词</b></summary>

```text
[Follow the agentic template in https://t.co/EOnZZHUyls and create a 9:16 Brand On Film micro-film for: [BRAND NAME]]
```

</details>

作者 [@AmirMushich](https://x.com/AmirMushich) · 来源 [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-471-swap-the-brand-in-a-vertical-film-template.md) (CC-BY-4.0) · [原帖](https://x.com/AmirMushich/status/2130669294908277159) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Compare two models on a potato still life

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-usecases-library/nano-banana-3/2026-12-10/2130490543255998889/image-1.jpg" alt="Compare two models on a potato still life" width="420">

<details>
<summary><b>📋 提示词</b></summary>

```text
half a potato in a glass beaker of water on pitch black, harsh left light, an upside-down blue chair at the bottom
```

</details>

作者 [@argofowl](https://x.com/argofowl) · 来源 [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-490-compare-two-models-on-a-potato-still-life.md) (CC-BY-4.0) · [原帖](https://x.com/argofowl/status/2130490543255998889) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Convert a map pin into an isometric landmark

<img src="https://pbs.twimg.com/media/HZDmWm-bIAABz_D.jpg" alt="Convert a map pin into an isometric landmark" width="420">

<details>
<summary><b>📋 提示词</b></summary>

```text
この場所を使って、ランドマークをアイソメトリック画像（建物のみ）にし、ゲーム『Theme Park』のスタイルで作成してください。
```

</details>

作者 [@tetumemo](https://x.com/tetumemo) · 来源 [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/convert-a-map-pin-into-an-isometric-landmark-c063.md) (CC-BY-4.0) · [原帖](https://x.com/tetumemo/status/2130457122223837379) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Infographic card: stay hydrated

<img src="https://banana3.pro/prompts/hydration-infographic-card.webp" alt="Infographic card: stay hydrated" width="420">

`SVG` `文字渲染`

<details>
<summary><b>📋 提示词</b></summary>

```text
Clean infographic-style card for social media about drinking water. A title at the top reads "STAY HYDRATED". Below it, three evenly spaced rows, each with a simple flat icon on the left and a short label on the right: a water glass with "8 GLASSES A DAY", a sun with "MORE WHEN IT'S HOT", and a lemon slice with "ADD SOME FRUIT". Soft aqua and white palette, rounded sans-serif type, plenty of white space, flat vector style. No other text.
```

</details>

作者 xianzhi2023 · 来源 [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#hydration-infographic-card) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Golden hour portrait in a sunflower field

<img src="https://banana3.pro/prompts/sunflower-field-golden-hour-portrait.webp" alt="Golden hour portrait in a sunflower field" width="420">

<details>
<summary><b>📋 提示词</b></summary>

```text
Outdoor portrait of a man in his thirties with vitiligo patches on his face and hands, laughing naturally as he stands among tall sunflowers at golden hour. He wears a faded olive work shirt and a straw hat pushed back. Low warm backlight creates a glowing rim around him, the sunflowers fade into soft bokeh behind. 85mm lens, natural skin texture, true-to-life color, an honest joyful mood.
```

</details>

作者 xianzhi2023 · 来源 [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#sunflower-field-golden-hour-portrait) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Sprite sheet: 3x3 jumping animation grid

<img src="images/fbf61d401d.webp" alt="Sprite sheet: 3x3 jumping animation grid" width="420">

<details>
<summary><b>📋 提示词</b></summary>

```text
Sprite sheet of a jumping illustration, 3x3 grid, white background, sequence,
frame-by-frame animation, square aspect ratio.
```

</details>

作者 [Google (Google Gemini cookbook — Get Started with Nano Banana)](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) · 来源 [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts#g-81) (Apache-2.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 凌晨三点面包房 6 格电影分镜表（严格锁定角色与冷暖光影连贯性）

<img src="images/fb682fab79.webp" alt="凌晨三点面包房 6 格电影分镜表（严格锁定角色与冷暖光影连贯性）" width="420">

`多图参考` `文字渲染` · 16:9 · 4K

> 3×2 宽屏分镜排布附带镜头景别与构图批注，从冷蓝月光空景递进至暖橙出炉面包，全程锁死面包师形象与厨房动线。

<details>
<summary><b>📋 提示词</b></summary>

```text
Create a clean 3x2 cinematic six-panel storyboard sheet on warm off-white paper with numbered shot captions and brief camera-composition notes beneath each 16:9 frame, telling the quiet morning story of a female artisan baker starting work at 3:00 AM. Panel 1: "EMPTY BAKERY KITCHEN — 3:00 AM" (static wide shot, cool blue moonlight through tall windows). Panel 2: "SHAPING DOUGH" (side medium shot, warm overhead lamp on hands and flour). Panel 3: "SLIDING TRAYS INTO THE OVEN" (over-shoulder medium shot, golden oven glow). Panel 4: "WAITING BY THE WINDOW" (calm profile holding a mug looking at rainy streetlamps). Panel 5: "FIRST CUSTOMER AT THE DOOR" (over-shoulder backlit silhouette at glass entry). Panel 6: "WARM BREAD & SHUTTERS RISE" (low close-up on steaming sourdough loaves beside a chalkboard reading "Fresh Bread 3AM"). Maintain strict character, apron, kitchen layout, and blue-amber color continuity across all six panels.
```

</details>

作者 [YouArt Open Source](https://github.com/youart-open-source/awesome-gpt-image-2-5-prompts) · 来源 [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#six-panel-3am-bakery-cinematic-storyboard) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Edit: one product in four colorways

<img src="https://banana3.pro/showcase/ec-sneaker-colorways.webp" alt="Edit: one product in four colorways" width="420">

<details>
<summary><b>📋 提示词</b></summary>

```text
Create a 2 by 2 grid showing this exact sneaker in four colorways: all white, sage green, navy blue and sand beige. Same shoe shape, materials, angle, lighting and light grey background in every cell. No text, no logos.
```

</details>

作者 xianzhi2023 · 来源 [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#edit-product-colorways-grid) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Edit: swap the model, keep the outfit

<img src="https://banana3.pro/showcase/model-swap.webp" alt="Edit: swap the model, keep the outfit" width="420">

<details>
<summary><b>📋 提示词</b></summary>

```text
Replace the woman with a man in his thirties with short curly brown hair and a neatly trimmed beard. Keep the exact same camel wool coat, cream turtleneck, blue jeans, white sneakers, pose, framing, studio backdrop and lighting unchanged.
```

</details>

作者 xianzhi2023 · 来源 [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#edit-swap-model-keep-outfit) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 东京独立咖啡杂志日英混排封面

<img src="images/fa975e2a79.webp" alt="东京独立咖啡杂志日英混排封面" width="420">

`HEX 锁色` `文字渲染` · 3:4 · 2K

> 将精致日文标题与暖调手冲咖啡纪实摄影结合，呈现日系独立出版物封面质感。

<details>
<summary><b>📋 提示词</b></summary>

```text
Independent Japanese lifestyle magazine cover (3:4) titled '珈琲時間' in refined bold Mincho typeface (#1E1B18) centered across the top in crisp white margin, paired with English sub-masthead 'TOKYO COFFEE JOURNAL • ISSUE 14' in subtle tracked sans-serif. Main cover photo: candid warm morning sunlight hitting a glass pour-over carafe and ceramic mug on a weathered cedar counter inside a quiet Shibuya kissaten. Bottom-left Japanese feature callout in clean Gothic font: '浅煎りの美学 / 渋谷・代官山 12選'. Authentic matte paper print look, accurate Japanese characters.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/multilingual-posters.json#poster-japanese-coffee-zine) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

## 分类导航

- [🧩 图层拆分](categories/layers.zh.md) - 查看本分类全部 74 个案例 →
- [🫧 透明 PNG 与贴纸](categories/transparent.zh.md) - 查看本分类全部 46 个案例 →
- [🔤 可编辑 SVG、字体与 HEX 配色](categories/svg-typography.zh.md) - 查看本分类全部 65 个案例 →
- [🎯 精准编辑与蒙版](categories/editing.zh.md) - 查看本分类全部 96 个案例 →
- [🧑‍🎨 角色与多图一致性](categories/character.zh.md) - 查看本分类全部 30 个案例 →
- [🖼️ 海报与版式](categories/posters.zh.md) - 查看本分类全部 30 个案例 →
- [🛍️ 产品与电商](categories/product.zh.md) - 查看本分类全部 31 个案例 →
- [📊 信息图、UI 与图解](categories/infographics-ui.zh.md) - 查看本分类全部 41 个案例 →
- [📷 摄影与人像](categories/photography.zh.md) - 查看本分类全部 81 个案例 →
- [🧊 3D、等距与插画](categories/illustration-3d.zh.md) - 查看本分类全部 25 个案例 →
- [🎮 游戏素材与 Live2D](categories/game-assets.zh.md) - 查看本分类全部 12 个案例 →
- [💬 漫画与分镜](categories/comics.zh.md) - 查看本分类全部 34 个案例 →
- [🔭 8K 与超分](categories/upscale-8k.zh.md) - 查看本分类全部 8 个案例 →
- [✨ 更多案例](categories/other.zh.md) - 查看本分类全部 28 个案例 →

## 来源与致谢

| 仓库 | 许可证 | 收录方式 | 案例数 |
|---|---|---|---|
| [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts) | MIT | 全文 | 10 / 0 |
| [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts) | MIT | 全文 | 24 / 0 |
| [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts) | MIT | 全文 | 75 / 0 |
| [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts) | CC-BY-4.0 | 全文 | 113 / 0 |
| [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library) | CC-BY-4.0 | 全文 | 63 / 0 |
| [RaphaelAI-OpenLab/awesome-nano-banana-3-prompts](https://github.com/RaphaelAI-OpenLab/awesome-nano-banana-3-prompts) | MIT (own templates only) | 全文 + 仅链接 | 8 / 6 |
| [plykitai/awesome-nano-banana-3-prompts](https://github.com/plykitai/awesome-nano-banana-3-prompts) | MIT (own blueprints only) | 全文 + 仅链接 | 10 / 4 |
| [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts) | none (repo) / CC-BY-4.0 + Apache-2.0 (Google docs) | 全文 + 仅链接 | 63 / 8 |
| [ailingqu/awesome-nano-banana-3-prompts](https://github.com/ailingqu/awesome-nano-banana-3-prompts) | MIT (code only) | 仅链接 | 0 / 24 |
| [GPTProto/awesome-nano-banana-3-prompts](https://github.com/GPTProto/awesome-nano-banana-3-prompts) | MIT (curation only) | 仅链接 | 0 / 33 |
| [BeatAPI/awesome-nano-banana-3-prompts](https://github.com/BeatAPI/awesome-nano-banana-3-prompts) | MIT tooling + CC BY 4.0 captions; third-party prompts retain rights | 仅链接 | 0 / 133 |
| [freebeatfit/awesome-nano-banana-3-prompts](https://github.com/freebeatfit/awesome-nano-banana-3-prompts) | MIT (code only) | 仅链接 | 0 |
| [evalcases/awesome-nano-banana-3-cases](https://github.com/evalcases/awesome-nano-banana-3-cases) | none | 仅链接 | 0 / 18 |
| [kibovrwa/nano-banana-3-prompts](https://github.com/kibovrwa/nano-banana-3-prompts) | none | 仅链接 | 0 / 4 |
| [neshath/nano-banana-3-prompts](https://github.com/neshath/nano-banana-3-prompts) | none | 仅链接 | 0 / 5 |
| [songtianlun/awesome-prompts](https://github.com/songtianlun/awesome-prompts) | MIT | 全文 | 0 |
| [CoderLim/awesome-nano-banana-3-prompts](https://github.com/CoderLim/awesome-nano-banana-3-prompts) | MIT (third-party excluded) | 观察中 | 0 |
| [sqwu/awesome-nano-banana-3](https://github.com/sqwu/awesome-nano-banana-3) | MIT (content belongs to original authors) | 观察中 | 0 |

_数量为「全文 / 仅链接」，按主来源统计。多个库里重复的案例会合并成一条，其他出处记录在 data/prompts.json 的 also_in 字段。_

## 自动更新机制

`scripts/sync.py` 会克隆 [`sources.yml`](sources.yml) 里的每个来源，用各自的解析器解析，按原帖 ID、规范化后的提示词和近似重复度去重，合并各家最好的元数据，并且只会**新增**案例。[同步工作流](.github/workflows/sync.yml) 每天北京时间 09:00（UTC 01:00）运行。数据在 [`data/prompts.json`](data/prompts.json)。

## 许可证

代码与整理：[MIT](LICENSE)。每条案例保留其来源的许可证和署名（见每张卡片）。「仅链接」的条目只包含我们自己写的标题/简介和原文链接。原作者如需修改署名或删除，请提 Issue，我们会把它加入 `data/removed.json`，之后不会再被导入。

Nano Banana 和 Gemini 是 Google LLC 的商标，本项目与 Google 无关。
