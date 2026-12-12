# Awesome Nano Banana 3 Prompts

**English** · [简体中文](README_zh.md)

[![Cases](https://img.shields.io/badge/cases-674-FACC15)](data/prompts.json) [![Sync](https://github.com/xianyu110/awesome-nano-banana-3-prompts/actions/workflows/sync.yml/badge.svg)](https://github.com/xianyu110/awesome-nano-banana-3-prompts/actions/workflows/sync.yml) [![Model](https://img.shields.io/badge/model-gemini--nano--banana--3-4285F4)](https://norcanvas.com) [![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

A curated, auto-updated collection of the best **Nano Banana 3** (Google `gemini-nano-banana-3`, released 2026-12-08) prompts and cases, merged from every public NB3 prompt library on GitHub - deduplicated, categorized and credited. A GitHub Action pulls new cases from each source every day.

> 🍌 **Try any prompt on [Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)** - an infinite canvas for AI images with Nano Banana 3 (1K-8K, layers, transparent PNG) built in. Browse 3,700+ more prompts in the [Nor Canvas prompt library](https://norcanvas.com/prompts?utm_source=github&utm_medium=awesome-nano-banana-3-prompts).

_674 cases · 399 with full prompts · 16 sources · updated 2026-12-12_

## What's new in Nano Banana 3

- **Layer decomposition** - split an image into 3-6 aligned layers (background, subjects, text) with the hidden background filled in (`gemini-nano-banana-3-layers`).
- **Native transparent PNG** - real alpha channel for stickers, icons and cut-outs (`gemini-nano-banana-3-transparent`).
- **Editable SVG & live text** - layered vector output where text stays editable.
- **HEX colors & font names** - brand-accurate recoloring and typography that follow exact codes.
- **Precision editing** - masks, click/selection edits and "change only X, keep everything else" with pixel-locked surroundings.
- **Multi-reference consistency** - keep characters and products identical across scenes.
- **Depth / normal maps & relighting** - perception outputs for 3D, parallax and relighting workflows.
- **1K / 2K / 4K native, up to 8K** with upscaling; optional search grounding and thinking level.

## Quick navigation

| Category | Cases |
|---|---|
| [🧩 Layer decomposition](categories/layers.md) | 79 |
| [🫧 Transparent PNG & stickers](categories/transparent.md) | 48 |
| [🔤 Editable SVG, typography & HEX](categories/svg-typography.md) | 80 |
| [🎯 Precision editing & masks](categories/editing.md) | 99 |
| [🧑‍🎨 Characters & multi-reference consistency](categories/character.md) | 36 |
| [🖼️ Posters & editorial](categories/posters.md) | 35 |
| [🛍️ Product & e-commerce](categories/product.md) | 33 |
| [📊 Infographics, UI & diagrams](categories/infographics-ui.md) | 48 |
| [📷 Photography & portraits](categories/photography.md) | 94 |
| [🧊 3D, isometric & illustration](categories/illustration-3d.md) | 29 |
| [🎮 Game assets & Live2D](categories/game-assets.md) | 18 |
| [💬 Comics & storyboards](categories/comics.md) | 35 |
| [🔭 8K & upscaling](categories/upscale-8k.md) | 8 |
| [✨ More cases](categories/other.md) | 32 |

## Featured cases

### Generate a sprite sheet and encoded sound together

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-10/2130742061485711704/gallery.gif" alt="Generate a sprite sheet and encoded sound together" width="420">

`hex-lock` `layers` `mask` `multi-ref` `text-render` `transparent`

<details>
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

### Localization-Ready SaaS Pricing Infographic

<img src="images/0292b2c971.webp" alt="Localization-Ready SaaS Pricing Infographic" width="420">

`hex-lock` `layers` `svg` `transparent` · 16:9 · SVG

> Generates a structured 3-column comparison infographic in vector SVG so marketing teams can swap EN/ZH/JA copy in seconds.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Design a clean vector SVG 3-step workflow infographic with editable live text and grouped <g> sections. Canvas background #F8FAFC. Top title: 'From Prompt to Production in 3 Steps' in bold geometric sans-serif (#0F172A). Three equal rounded cards side by side with numbered circular badges (#4F46E5): Step 01 'Generate Layered Art', Step 02 'Lock Brand HEX & Fonts', Step 03 'Export SVG & RGBA PNG'. Include a minimal flat vector icon above each step title and clean 2-line body text below. Strictly flat vector fills, no raster textures, balanced padding for easy text localization.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/live-text-svg.json#svg-multilingual-infographic-card) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Compare macro views of an openworked watch

<img src="https://pbs.twimg.com/media/HZCfp9yXkAAjDET.jpg" alt="Compare macro views of an openworked watch" width="420">

`8k` `layers` `text-render` `transparent`

<details>
<summary><b>📋 Prompt</b></summary>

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

By [@maxxmalist](https://x.com/maxxmalist) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/compare-macro-views-of-an-openworked-watch-u106.md) (CC-BY-4.0) · [Original post](https://x.com/maxxmalist/status/2130378622100009461) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Giant Uppercase City-Name Landmark Integration Poster

<img src="images/421a5610c2.webp" alt="Giant Uppercase City-Name Landmark Integration Poster" width="420">

`8k` `hex-lock` `svg` `text-render` · 3:4 · 4K

> Turn a bold uppercase city name into the structural canvas itself—weaving iconic bridges, skylines, cafés, and transit into and around crisp vector letterforms.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create a clean, modern typographic travel poster where the city name itself becomes the composition. Render the city name in large, bold, uppercase sans-serif letters spanning the width of the artwork. Seamlessly integrate the city's most iconic landmarks, architecture, monuments, streets, transportation, cultural symbols, cafés, bridges, parks, skylines, sculptures, waterfronts, historic buildings, and local details into, around, and inside the letters. Let landmarks naturally interact with the typography while preserving legibility.
Use an elegant flat vector illustration style with crisp geometric shapes, minimal detail, clean outlines, subtle shadows, and a premium editorial aesthetic. Maintain a limited color palette of deep navy, warm cream, muted red, and soft gray-blue for a timeless travel-poster look.
Add small decorative elements such as street lamps, trees, clouds, birds, benches, bicycles, fountains, trams, ferries, or other city-specific objects where appropriate. Keep generous negative space with a clean background and perfectly balanced composition.
Ensure every landmark, architectural style, vehicle, sign, and cultural element is accurate to the chosen city—avoid generic or incorrect landmarks. If desired, include a small elegant tagline beneath the city name (such as a famous nickname or slogan) in minimal typography.
Style: premium flat vector, minimalist travel poster, geometric illustration, editorial design, tourism branding, clean typography, high contrast, ultra-sharp lines, museum-quality print, modern graphic design, centered composition, scalable SVG aesthetic, 8K resolution.
```

</details>

By [Goodmanprotocol](https://x.com/Goodmanprotocol) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#city-name-landmark-typographic-poster) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 1970s Retro Pop-Art Swiss Grid High-Density Info Poster

<img src="images/de4b54d41e.webp" alt="1970s Retro Pop-Art Swiss Grid High-Density Info Poster" width="420">

`hex-lock` `layers` `svg` `text-render` · 16:9 · 4K

> Pack 6–7 modular infographic cells separated by bold black Swiss grid lines on warm #F5F0E6 cream paper with salmon, sky blue, mustard, and inverted warning blocks.

<details>
<summary><b>📋 Prompt</b></summary>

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

By [2slides Community](https://github.com/2slides/awesome-nano-banana-ppt-prompts) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#retro-pop-swiss-grid-infographic-poster) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Editable Cloud Architecture Diagram (SVG)

<img src="images/e64f0cda9f.webp" alt="Editable Cloud Architecture Diagram (SVG)" width="420">

`hex-lock` `layers` `svg` `text-render` · 16:9 · SVG

> Outputs a crisp technical system diagram with grouped <g> components and real <text> labels you can rename directly in Figma or VS Code.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Generate a clean modern technical architecture diagram as a layered vector SVG with editable live <text> nodes and semantic <g> groups. White background (#FFFFFF), minimalist flat Swiss-grid style. Flow left to right: 'Client App' -> 'Edge CDN' -> 'API Gateway' -> three parallel service boxes ('Auth Service', 'Image Worker', 'Billing Engine') -> 'Cloud Database' and 'Object Storage'. Use #0F172A for primary strokes and labels, #2563EB for active highlight borders, #EFF6FF for soft card fills, and clean sans-serif typography (Inter). Keep all connector arrows orthogonal with crisp arrowheads and aligned spacing.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/live-text-svg.json#svg-architecture-diagram) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Geometric Brand Emblem & Wordmark Lockup

<img src="images/f3b93a1155.webp" alt="Geometric Brand Emblem & Wordmark Lockup" width="420">

`hex-lock` `layers` `svg` `text-render` · 16:9 · SVG

> Produces a scalable vector logo mark paired with editable brand wordmark and tagline in separate SVG groups.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create a timeless geometric brand logo lockup as a clean layered vector SVG with editable <text> elements. Left icon group (<g id='mark'>): an interlocking minimalist banana-leaf and prism monogram built from pure geometric curves in #FACC15 and #18181B. Right typography group (<g id='wordmark'>): bold modern sans-serif wordmark 'NANO STUDIO' in #18181B with smaller tracked-out subtext 'PRECISION VISUAL AI' in #71717A underneath. Pure white canvas (#FFFFFF), zero gradients or raster noise, crisp Bézier paths suitable for favicon and print.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/live-text-svg.json#svg-minimal-brand-badge) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### WPA Vintage National Park Screenprint Landscape Poster

<img src="images/fa73d5fa5e.webp" alt="WPA Vintage National Park Screenprint Landscape Poster" width="420">

`8k` `svg` `text-render` `upscale` · 16:9 · 8K

> Capture heroic mountain silhouettes, hazy atmospheric layers, authentic screen-print ink grain, and bold vintage poster typography in burnt orange, sage, and navy.

<details>
<summary><b>📋 Prompt</b></summary>

```text
WPA National Park poster style, flat vector illustration, majestic mountain landscape, limited color palette of burnt orange, sage green, and navy blue, screen print texture, bold vintage typography, hazy atmospheric perspective, heroic and timeless
```

</details>

By [2slides Community](https://github.com/2slides/awesome-nano-banana-ppt-prompts) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#wpa-national-park-vintage-screenprint-poster) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Fantasy Sunset Sky-Island Storyboard & Multilingual Posters

<img src="images/00dd89a9ac.webp" alt="Fantasy Sunset Sky-Island Storyboard & Multilingual Posters" width="420">

`layers` `multi-ref` `text-render` · 16:9 · 2K · 🖼️ ref

> Generate consistent fantasy world-building sunset keyframes localized into EN/ZH/JA editable poster layers.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create an epic painterly sunset floating sky-island fantasy landscape keyframe with warm golden atmospheric haze, cascading waterfalls, and silhouetted airships; preserve identical composition across 3 localized campaign poster variants (EN / ZH / JA) with clean editable typography layers.
```

</details>

By [David Revoy (CC BY 4.0)](https://www.peppercarrot.com) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#studio-agent-floating-island-multilang) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Travel poster comparison

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/e90ac791-469110.jpg" alt="Travel poster comparison" width="420">

`8k` `layers` `text-render`

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create a premium luxury travel poster for {DESTINATION}, designed as an elegant collectible tourism advertisement.

Main Subject: A joyful young female traveler sits naturally on a beautifully crafted miniature globe inspired by {DESTINATION}. She wears modern neutral-toned travel clothing and white sneakers, holds a vintage camera, and expresses a relaxed, adventurous spirit.

Miniature World: Transform the globe into a highly detailed miniature diorama featuring {DESTINATION}'s most iconic landmarks, architecture, mountains, coastlines, forests, rivers, villages, transportation, and famous attractions. Blend everything into a seamless handcrafted paper-cut world with realistic miniature textures.

Surrounding Details: Add authentic destination-inspired elements, including traditional food, flowers, cultural artifacts, wildlife, flags, passport stamps, souvenirs, local transportation, and recognizable cultural symbols.

Typography & Layout:

- Top: Display "{DESTINATION}" in oversized, elegant serif typography spanning almost the entire width.
- Below the title: Add the handwritten slogan "{DESTINATION TAGLINE}".
- Top left: "Collect Moments. Not Things."
- Top right: A circular tourism badge featuring "{DESTINATION TOURISM SLOGAN}".
- Left side: A clean vertical icon list featuring New Places, Real Stories, Local Flavors, Slow Travel, and Lasting Memories.
- Bottom: Arrange premium miniature souvenirs, local foods, flowers, cultural objects, and destination-inspired transportation.
- Bottom caption: "Travel. Experience. Live."

Visual Style: Premium tourism campaign, luxury editorial design, handcrafted paper sculpture, layered paper-cut artwork, miniature diorama, realistic clay-model aesthetic, ultra-detailed textures, cinematic composition, soft warm natural lighting, subtle volumetric effects, ambient occlusion, gentle depth of field, cream background, muted earth-tone palette, sophisticated typography, balanced composition, photorealistic details, 8K quality.

Overall Feel: A sophisticated, immersive and visually rich collectible travel poster that captures the culture, identity, beauty, and spirit of {DESTINATION}.
```

</details>

By [@Goodmanprotocol](https://x.com/Goodmanprotocol) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-729.md) (CC-BY-4.0) · [Original post](https://x.com/Goodmanprotocol/status/2131413068647469110) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Semantic Word-as-Object Minimalist Typography Logo

<img src="images/403fad1155.webp" alt="Semantic Word-as-Object Minimalist Typography Logo" width="420">

`hex-lock` `svg` `text-render` · 1:1 · 4K

> Sculpt a single brand word so the letterforms themselves physically embody the word's meaning in crisp black-and-white graphic design.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create a typographic illustration shaped like a {OBJECT}, where the text itself forms the shape — bold and playful lettering style that fills the entire silhouette — letters adapt fluidly to the curves and contours of the object — vibrant and contrasting color palette that fits the theme — background is solid and enhances the focus on the main shape — vector-style, clean, high resolution, poster format, 1:1 aspect ratio.
```

</details>

By [aziz4ai](https://x.com/aziz4ai) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#word-as-object-editorial-typography-logo) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### KYOTO poster decomposed into 4 registered layers

<img src="images/523246d047.webp" alt="KYOTO poster decomposed into 4 registered layers" width="420">

`layers` `text-render` `transparent` · 🖼️ ref

<details>
<summary><b>📋 Prompt</b></summary>

```text
Decompose this image into 4 separate full-canvas registered layers, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer): (1) the clean, fully inpainted background with all foreground subjects and text removed, (2) the vermilion torii gate isolated at its exact original position and size on a transparent background, (3) the calico cat and stone lantern isolated at their exact original position and size on a transparent background, and (4) the 'KYOTO' title lettering isolated at its exact original position and size on a transparent background.
```

</details>

By [Google (Gemini API docs — Nano Banana image generation)](https://ai.google.dev/gemini-api/docs/image-generation#decompose-poster-layers) · Source [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts#g-35) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Oversized Futuristic Comfort Clog Apple-Meets-Fashion Campaign

<img src="images/56cf53f89f.webp" alt="Oversized Futuristic Comfort Clog Apple-Meets-Fashion Campaign" width="420">

`8k` `text-render` `upscale` · 3:4 · 8K

> Stage a relaxed model leaning against a giant sculpted clog on a glossy reflective studio floor backed by a sky-blue-to-lavender gradient and towering behind-subject typography.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Hyper-realistic premium product advertisement: an oversized futuristic comfort clog sits on a smooth glossy reflective floor. A modern model in soft neutral-toned athleisure (off-white / beige) leans casually against the giant shoe with a relaxed, confident posture.

Backdrop: clean gradient flowing from soft sky blue into subtle lavender, with massive bold sans-serif typography reading "STEP INTO EASE" stretched vertically, partially tucked behind the subject.

Lighting: high-end studio lighting, soft highlights, gentle floor reflections, and a subtle rim light tracing the model and the product for depth.

Composition: editorial magazine layout, subject perfectly centered, generous negative space, luxury campaign mood.

Small minimal copy at the bottom: "Designed for all-day comfort. Made to move with you."

Style: ultra-clean Apple-style minimalism crossed with a fashion campaign, hyper-realistic, premium commercial photography, 8K, razor-sharp detail.
```

</details>

By [iamaiistudio](https://x.com/iamaiistudio) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#giant-futuristic-comfort-clog-campaign) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### “PARIS JAZZ 2026” layered SVG poster

<img src="images/7d80fc93c6.webp" alt="“PARIS JAZZ 2026” layered SVG poster" width="420">

`layers` `svg` `text-render`

<details>
<summary><b>📋 Prompt</b></summary>

```text
A minimalist mid-century modern poster for a jazz festival in Paris, bold geometric saxophone silhouette, warm terracotta, navy, and cream palette, clean title 'PARIS JAZZ 2026'.
```

</details>

By [Google (Gemini API docs — Nano Banana image generation)](https://ai.google.dev/gemini-api/docs/image-generation#svg-layering) · Source [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts#g-44) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Create ornate gothic lace lettering

<img src="https://pbs.twimg.com/media/HZATh7NaIAAsnTs.jpg" alt="Create ornate gothic lace lettering" width="420">

`layers` `text-render` `transparent`

<details>
<summary><b>📋 Prompt</b></summary>

```text
Macro of dark gothic lace with motifs of bats, thorny roses, moths, skulls and bananas woven into a dense pattern, the phrase "Nano Banana 3" formed by these motifs clustering in blackletter-like shapes. No typeface, no font, letters lopsided and hand-worked, barely legible at first glance. Fine see-through mesh, intricate detail. Transparent background, no background, isolated cutout.
```

</details>

By [@nmatares](https://x.com/nmatares) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/create-ornate-gothic-lace-lettering-u221.md) (CC-BY-4.0) · [Original post](https://x.com/nmatares/status/2130348780839215546) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 5-Layer Luxury Skincare Campaign Scene

<img src="images/8440fcfe95.webp" alt="5-Layer Luxury Skincare Campaign Scene" width="420">

`hex-lock` `layers` `text-render` · 3:4 · 4K

> Separates travertine pedestal, frosted glass serum bottle, botanical shadows, water droplets, and brand copy into independent layers.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Design a luxury botanical skincare campaign key visual optimized for 5-layer decomposition. Layer 1 (Background): warm sunlit travertine stone wall (#EFEAE1) with soft natural studio light. Layer 2 (Pedestal): minimalist fluted travertine plinth centered in the lower third. Layer 3 (Hero Product): a frosted amber glass dropper serum bottle with brushed gold collar standing upright on the plinth, crisp specular highlights. Layer 4 (Atmospheric Overlay): delicate eucalyptus leaf shadow cast across the top-right corner and subtle translucent water mist. Layer 5 (Typography): refined serif headline 'BOTANICA SERUM' in #1F2421 at top center with generous negative space. Ensure clean edges on the bottle and pedestal for lossless layer repositioning.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/layer-decomposition.json#layered-skincare-campaign-kit) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Cinematic Sepia Double-Exposure Editorial Fashion Portrait

<img src="images/a3c76442cd.webp" alt="Cinematic Sepia Double-Exposure Editorial Fashion Portrait" width="420">

`layers` `mask` `transparent` · 3:4 · 4K · 🖼️ ref

> Blend a translucent close-up profile with a full-body studio stance using 100% facial reference lock, warm sepia grading, and a golden upper-right light leak.

<details>
<summary><b>📋 Prompt</b></summary>

```text
A cinematic double-exposure fashion portrait featuring a woman with the uploaded face used 100% as reference, wearing stylish metallic aviator sunglasses. The composition artfully blends a large, semi-transparent close-up profile of her face on the left with her full-body figure standing confidently on the right. She wears an open, light-grey textured corduroy shirt layered over a dark grey fitted t-shirt and dark denim jeans, posing naturally with her hands in her pockets. She has long, flowing dark hair, flawless skin, elegant feminine features, and a confident, sophisticated expression.

The background is a minimalist neutral studio setting, allowing the double-exposure composition to remain the visual focus. The color grading features a sophisticated warm desaturated sepia and charcoal palette, enhanced by a soft golden-orange light-leak flare in the upper-right corner. Professional 85mm lens photography with high-contrast yet soft cinematic lighting accentuates the fabric textures, facial details, and layered portrait effect.

Ultra-realistic skin texture, luxury fashion-editorial aesthetic, premium magazine-cover quality, subtle film grain, cinematic depth, elegant shadows, refined color grading, modern retro-inspired styling, masterpiece composition, ultra-sharp focus, visually striking storytelling, high-end commercial fashion campaign look.
```

</details>

By [Anaya_Ai12](https://x.com/Anaya_Ai12) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#double-exposure-editorial-fashion-portrait) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Blueprint & Pop-Logic HEX-Locked Lab Manual Slide System

<img src="images/b3423c1cb2.webp" alt="Blueprint & Pop-Logic HEX-Locked Lab Manual Slide System" width="420">

`hex-lock` `svg` `text-render` · 16:9 · 4K

> Enforce an exact 5-HEX engineering design system (#F2F2F2 grid, #B8D8BE sage blocks, #E91E63 alert pink, #FFF200 highlighter, #2D2926 hairline ink) with coordinate tags.

<details>
<summary><b>📋 Prompt</b></summary>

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

By [2slides Community](https://github.com/2slides/awesome-nano-banana-ppt-prompts) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#blueprint-pop-logic-hex-slide-system) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Compare two models across nine visual scenarios

<img src="https://pbs.twimg.com/media/HZCfOxvaQAA-LwS.jpg" alt="Compare two models across nine visual scenarios" width="420">

`8k` `multi-ref` `svg`

<details>
<summary><b>📋 Prompt</b></summary>

```text
A raw, candid handheld documentary photograph taken from the perspective of a
commuter stepping out of a car during a bumper-to-bumper evening rush-hour
traffic jam on a wet, elevated urban highway overpass in a modern Chinese city
right after heavy rain. Wet asphalt glistens with smeared red brake lights from
rows of ordinary sedans, SUVs, and taxis; damp weathered concrete guardrails and
an authentic green Chinese highway overhead sign reading "机场高速 出口 2km" frame the
midground. Dozens of ordinary commuters in damp raincoats and jackets have
stepped out onto the wet highway, frozen in silent awe, staring upward and
holding up smartphones—whose glowing tiny screens visibly capture the sky above.
Dominating the entire upper sky, partially veiled behind drifting dark gray
stratocumulus rain clouds and faded realistically through Earth's thick
atmospheric blue haze, looms an incomprehensibly massive ringed gas giant
planet. Subtle bands of turbulent atmospheric storms and razor-thin translucent
icy rings arc across half the horizon, casting an eerie, cold, low-contrast
eclipse-like twilight across the wet car roofs and puddles. Shot on a 24mm
full-frame documentary lens, unpolished natural overcast lighting, subtle ISO
grain, slight rainwater mist on lens edge, zero CGI gloss, looks like a leaked
real-world news photograph from the end of history.
```

</details>

By [@ZondarkAI](https://x.com/ZondarkAI) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/compare-two-models-across-nine-visual-scenarios-c092.md) (CC-BY-4.0) · [Original post](https://x.com/ZondarkAI/status/2130381504899666001) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Layered SaaS Product Launch Isometric Scene

<img src="images/b7411e4a58.webp" alt="Layered SaaS Product Launch Isometric Scene" width="420">

`hex-lock` `layers` `svg` · 16:9 · 2K

> Splits a dark-mode SaaS hero visual into backdrop mesh, floating UI cards, 3D glass badge, and callout annotations for web parallax.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Generate a modern dark-mode SaaS hero illustration structured into 4 distinct layers for web parallax animation. Layer 1 (Background): deep obsidian canvas (#0B0F19) with a soft radial indigo-cyan glow (#3B82F6 to #06B6D4) centered behind the scene. Layer 2 (Main UI Panel): sleek frosted-glass analytics dashboard card tilted slightly in isometric perspective showing clean revenue line chart and metric pills. Layer 3 (Floating Widgets): two smaller detached notification cards ('+42% Conversion', 'Live Sync Active') hovering in the foreground left and right. Layer 4 (Icon Accent): a luminous 3D glass lightning emblem in the upper right. Crisp vector-like edges, zero overlap clutter between layers.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/layer-decomposition.json#layered-saas-bento-hero) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Neuro-AI Hybrid Cognitive System Technical Handbook Infographic

<img src="images/bdb61f3b52.webp" alt="Neuro-AI Hybrid Cognitive System Technical Handbook Infographic" width="420">

`layers` `svg` `text-render` · 1:1 · 4K

> Pair a central brain-and-circuitry render with glowing electric-blue and violet neural overlays, modular telemetry panels, and crisp scientific callout labels.

<details>
<summary><b>📋 Prompt</b></summary>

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

By [YaZoraiz](https://x.com/YaZoraiz) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#neuro-ai-hybrid-cognitive-system-infographic) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 3x3 Die-Cut 3D Clay Developer Mascot Sticker Sheet (True Alpha PNG)

<img src="images/c27af85d06.webp" alt="3x3 Die-Cut 3D Clay Developer Mascot Sticker Sheet (True Alpha PNG)" width="420">

`multi-ref` `text-render` `transparent` · 3:4

> Generates a 3x3 grid of 9 consistent 3D matte clay Shiba Inu developer mascot stickers with die-cut white borders, crisp English captions, and true RGBA alpha transparency.

<details>
<summary><b>📋 Prompt</b></summary>

```text
A 3x3 grid die-cut sticker sheet of nine adorable 3D matte clay developer mascot stickers featuring the same round-headed Shiba Inu wearing oversized tortoiseshell glasses and a sage-green hoodie, isolated on a completely transparent background with true alpha transparency, no solid backdrop, no checkerboard pattern, no white rectangle background. Each sticker has a crisp thick white die-cut outline and a neat bold rounded English caption below: "SHIP IT", "LGTM", "COFFEE", "BUG?!", "DEPLOY", "ON CALL", "MERGED", "BRB", "FIXED". Pixar-inspired tactile clay shader, soft studio rim lighting, clean isolated alpha edges, consistent character proportions across all 9 stickers, ultra sharp typography.
```

</details>

By [magiccodelab](https://github.com/magiccodelab) · Source [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts/blob/main/prompts/001-transparent-3d-clay-sticker-sheet.json) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Campaign Poster 4-Layer Decomposition With Background Inpainting

<img src="images/cbcc6c0df4.webp" alt="Campaign Poster 4-Layer Decomposition With Background Inpainting" width="420">

`layers` `text-render` `transparent` · 4:5 · 4K · 🖼️ ref

> Decompose a flattened campaign poster into clean background, hero subject, foreground props, and typography layers while reconstructing hidden background pixels.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Perform smart layer decomposition on the uploaded flattened campaign poster, separating it into 4 layers (clean background, hero product, foreground botanicals, headline typography) delivered as an aligned RGBA PNG stack with alpha mattes. Cleanly inpaint every occluded background area behind the removed product, cast shadows, and headline letters so the background plate is 100% seamless when subjects are repositioned or animated in Figma or After Effects.
```

</details>

By [OpenDesign Lab](https://open-design.ai) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#layer-decomp-campaign-poster-psd-split) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Minimalist Food Packaging Blending Photorealism & Printed Line Art

<img src="images/cd6faf4a2a.webp" alt="Minimalist Food Packaging Blending Photorealism & Printed Line Art" width="420">

`hex-lock` `layers` `text-render` · 4:3

> Seamlessly aligns a photorealistic flaky butter croissant emerging from a kraft bakery sleeve with minimalist black contour line art printed directly on the paper surface.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Minimalist editorial studio flat-lay photograph on a pure matte off-white surface (#F7F5F0), 4:3 horizontal composition. A freshly baked golden-brown flaky butter croissant emerging halfway out of a sleek unbleached ivory kraft bakery paper sleeve. The exposed half of the croissant outside the paper bag is 100% hyper-realistic food photography with crisp laminated pastry layers and tiny crumbs; the concealed half inside the bag continues seamlessly as a clean minimalist black ink contour line-art illustration printed directly onto the paper sleeve, aligning perfectly edge-to-edge with the real croissant silhouette. Small refined black sans-serif typography printed in the lower-right corner of the paper bag reads "ATELIER FARINE · PARIS". The illustration stays strictly printed on the paper texture with subtle paper grain and soft directional morning window shadow, zero floating ink, witty modern luxury packaging design.
```

</details>

By [magiccodelab](https://github.com/magiccodelab) · Source [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts/blob/main/prompts/007-minimalist-packaging-lineart-blend.json) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

## Latest additions

### Six species profile sheets

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/b9c595b0-256480.jpg" alt="Six species profile sheets" width="420">

`text-render`

<details>
<summary><b>📋 Prompt</b></summary>

```text
地球異星生命檔案 × Scientific Imaging 科學成像 × Low-key Photography 低調攝影 × Scientific Visualization 科學可視化 × Integrated Editorial Typography 融合式編輯排版。

依序為以下六種真實存在且具有強烈外星感的地球生物，各創作一張現代科幻風格的生物檔案。

EA 001｜小口管眼魚（Macropinna microstoma）
透明頭罩、可旋轉管狀眼、微光視覺。

EA 002｜大鰭魷魚（Magnapinna spp.）
大型鰭、肘狀彎折附肢、超長絲狀腕足與觸腕。

EA 003｜球形放射蟲（Spumellaria）
矽質骨架、放射對稱、精密網孔結構。

EA 004｜絨毛管水母（Apolemia lanosa）
群體生命、功能單元分工、鏈式捕食結構。

EA 005｜多頭絨泡菌（Physarum polycephalum）
多核單細胞、網絡重組、路徑優化能力。

EA 006｜鱗角腹足蝸牛（Chrysomallon squamiferum）
黑色族群的硫化鐵礦化鱗片、化學合成共生、深海熱液環境。

保留各種生物真實的形態、生理構造、身體比例、色彩、材質及生態習性。

根據生物自身的尺度與棲息環境，自由選擇水下攝影、微距攝影、顯微成像等科學影像方式，運用具有物理可信度的低調光影與真實生態空間，營造深邃、神秘而富有視覺衝擊力的異星生命氛圍。

突出最具辨識度的生物形態，根據其特殊構造與生命機制，自由選擇局部放大、結構引線、比例比較、功能示意、顯微構造或生理機制圖解等解析方式。

採用現代科幻風格的大字體編輯排版，統一使用 EARTH ALIENS｜地球異星生命檔案作為系列標識。

突出檔案編號、生物中文名稱及拉丁文分類名稱，呈現三項核心生物特徵，每項以醒目的繁體中文關鍵詞搭配20字以內的簡短說明。

基本生物資訊以大字數據與簡潔圖形呈現，另以一句精煉文字揭示其具有外星感的核心原因。

以生物影像為絕對視覺核心，使科學解析與文字自然融入生態背景。建立鮮明的文字層級、清晰的圖地對比及充足留白，確保手機正常瀏覽時文字清晰可讀。

六張保持統一的系列設計語言，根據各種生物特徵自由變化構圖、視角、配色、背景及資訊布局。

所有生物學資訊以可核實的科學事實為依據，明確區分生態影像、科學示意與實驗結果，避免虛構器官、能力及數據。無法確認的精確數據不予標註。

避免過度銳化、虛假生物發光、裝飾性科技線框、密集資訊卡片及重複解析內容。

2:3 直式，逐張獨立單圖。
左下深藍小圓點，後接白色極細體 DeepBlue。
n=6
```

</details>

By [@DeepBlueX0](https://x.com/DeepBlueX0) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-840.md) (CC-BY-4.0) · [Original post](https://x.com/DeepBlueX0/status/2131629480842256480) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Food in four panels

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/179d1f0b-990087.jpg" alt="Food in four panels" width="420">

`layers`

<details>
<summary><b>📋 Prompt</b></summary>

```text
2x2 grid, do this for 4 famous asian meals  scene: "AR Culinary Deconstruction" target_variable: "$DISH_NAME" environment: "Clean white studio, soft overhead softbox" physical_layer:   base: "Textured dark slate + clean white plate"   food: "Semantic inference: Separate primary ingredients of $ DISH_NAME"   actor: "1/12 scale plastic country of origin chef action figure posing with tools"   prop: "Background Menu box displaying completed $ DISH_NAME" digital_layer:   ui_type: "Frosted glass spatial UI cards"   ui_content: "Semantic inference: Flavor radar chart for $ DISH_NAME"   fx: "Floating flat graphic steam and herbs"
```

</details>

By [@Gdgtify](https://x.com/Gdgtify) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-731.md) (CC-BY-4.0) · [Original post](https://x.com/Gdgtify/status/2131405647035990087) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Two sequin dress portraits

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/3495da6c-257450.jpg" alt="Two sequin dress portraits" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
Full body fashion shot against a green limewash studio background. Sony A7Rv full-frame camera, 85mm lens, f/4 aperture. Soft flash photography with gradual fall-off. Use same face, hair and makeup to create a female fashion supermodel.

New attire: She wears a tight sleeveless high-neck mini dress running to mid-thighs. The dress is made of gold hollow circular disc sequins. Gold glossy leather sandals with ankle buckle straps, single toe straps, half to one inch platforms and long chunky heels.

Body Pose:
• Torso: Her body faces forward with a relaxed posture and her back resting against the wall.
• Head: Her head is angled slightly up with her gaze directed straight at the camera.

Arm Poses:
• Right Arm: Her right arm is bent at the elbow, resting her hand lightly on the front of her right thigh with relaxed fingers.
• Left Arm: Her left arm hangs straight down alongside her body, with her fingers grazing the outer edge of her left thigh.

Leg Poses:
• Legs: Her legs are crossed at the ankles, with her right leg crossed over in front of her left leg.
• Knees and Feet: Her right knee is bent forward while her weight rests mostly on her straight left leg, keeping both feet flat on the floor.
```

</details>

By [@asheem01](https://x.com/asheem01) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-792.md) (CC-BY-4.0) · [Original post](https://x.com/asheem01/status/2131418508915257450) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Supercar reinterpretations

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/029e2c1e-851720.jpg" alt="Supercar reinterpretations" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
I want you to take this old midjourney image and make it look like a photoreal place. Use my original prompt to have context for what this is supposed to be:

"supercar
```

</details>

By [@wartech_ari](https://x.com/wartech_ari) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-800.md) (CC-BY-4.0) · [Original post](https://x.com/wartech_ari/status/2131483012239851720) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### History from coordinates

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/183084bf-709149.jpg" alt="History from coordinates" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create an image at 31.7785° N, 35.2296° E, April 3, 33 CE, 15:00 hours.
```

</details>

By [@albertocardenas](https://x.com/albertocardenas) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-825.md) (CC-BY-4.0) · [Original post](https://x.com/albertocardenas/status/2131468368284709149) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Dense Japanese diagrams

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/5e0a9b33-066360.jpg" alt="Dense Japanese diagrams" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
青色申告を霞が関風のポンチ絵で詳細解説した文字ぎゅうぎゅうの画像生成して
```

</details>

By [@tetumemo](https://x.com/tetumemo) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-807.md) (CC-BY-4.0) · [Original post](https://x.com/tetumemo/status/2131381486008066360) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Four workflow layouts

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/b27c3d31-029959.jpg" alt="Four workflow layouts" width="420">

`text-render`

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create four separate portrait 4:5 versions of this workflow graphic, not a collage. Keep the same three nodes, arrows, checkmark, colors and visual style. Vary only the composition: 1. centered horizontally, 2. placed in the lower third with space above for a headline, 3. arranged vertically, 4. compact and centered. Keep the full graphic visible in every version. Add no text or objects.
```

</details>

By [@MyPassion_M9T](https://x.com/MyPassion_M9T) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-810.md) (CC-BY-4.0) · [Original post](https://x.com/MyPassion_M9T/status/2131472633783029959) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Swap a character in place

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/7e0a31dd-383125.jpg" alt="Swap a character in place" width="420">

`hex-lock` `layers`

<details>
<summary><b>📋 Prompt</b></summary>

```text
{"meta":{"image_quality":"High","image_type":"Photo","resolution_estimation":"1080x1440","camera_characteristics":{"noise":"Low","sharpness":"Sharp","artifacts":"Compression","lens_character":{"type":"Wide","distortion":"Mild","focal_feel":"Phone"}},"transfer_mode":"identity_preserved_single_target_replacement_multi_subject_scene_retention"},"subject_selection":{"person_count_visible":1,"primary_subject":"single_replaceable_subject","selection_basis":["dominant_in_frame","closest_to_camera","most_centered","largest_visible_body_area"],"secondary_subjects":"scene_preserved_not_replaced"},"global_context":{"scene_description":"Warm, elegant bedroom with antique off-white furniture, plush rug, and hardwood flooring.","environment_type":"Indoor","time_of_day":"Evening","lighting":{"source":"Artificial","direction":"Side","quality":"Soft","color_temp":"Warm","contrast":"Medium","light_character":{"type":"Natural","falloff":"Soft","specularity":"Low"},"shadow_behavior":{"presence":"Soft","edge":"Soft","direction":"Behind","distance_from_subject":"Close","intensity":"Low"},"surface_response":{"skin_specularity":"Medium","highlight_behavior":"Soft","shadow_rolloff":"Soft"}}},"composition":{"camera_angle":"Low","framing":"Medium","depth_of_field":"Moderate","subject_layout":"Centered crouching figure reflected in mirror frame","interaction_structure":"Solo subject taking mirror selfie","occlusion_structure":"Partial mirror frame along outer boundaries"},"primary_subject":{"role_in_scene":"Mirror selfie subject","pose_description":"Crouched on rug, resting on folded right leg, left knee upright with foot grounded, holding phone to face.","body_orientation":"Torso three-quarters left, hips rotated, head turned toward mirror","body_physics":{"weight_distribution":"back","gravity_effect":"Medium","soft_tissue_behavior":"Natural","compression_zones":"Under thigh resting on heel, seated hip, bent joints","tension_areas":"Raised knee tights stretch, taut bodysuit across chest"},"perspective_behavior":{"foreshortening":"Mild","foreground_emphasis":"Medium","camera_to_body_distance":"Close","distortion_on_body":"Mild"},"expression_state":"playful","expression_intensity":"moderate","wardrobe":{"outfit_description":"Form-fitting black long-sleeve bodysuit paired with textured white lace tights and glossy black platform Mary Janes.","materials":["Stretch cotton","Textured lace knit","Patent leather"],"colors":["#080808","#F0ECE6"],"fit":"Fitted","layering":"Yes","wear_state":"New","fabric_behavior":{"stretch":"High","thickness":"Thin","structure":"Soft","edge_response":"Tight","opacity":"Semi"},"accessories":["Phone in dark case"]},"secondary_subjects":[],"environment_assets":{"background_elements":["Carved off-white vanity with mirror and stool","Cane-inset headboard and white ruffled bedding","Nightstand with glowing shaded lamp","Gold mirror edge"],"surfaces_textures":["White shag carpet","Polished wood floor","Painted plaster wall"]},"style_constraints":{"mood":"Intimate, relaxed, UGC mirror capture","aesthetic":"UGC","post_processing":"Warm tone bias, gentle digital compression"},"texture_fidelity":{"skin":"Natural","hair":"Frizzy","fabric_detail":"High","material_response":"Glossy"},"reconstruction_notes":{"transfer_priority":["Pose","Clothing","BodyPhysics","LightingIntegration","ShadowAccuracy","CameraRealism","Perspective","Environment","Mood"],"identity_lock":"Preserve identity from target image while allowing full physical lighting interaction","scene_lock":"Maintain composition; replace only primary subject"}}
```

</details>

By [@socialart_ai](https://x.com/socialart_ai) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-738.md) (CC-BY-4.0) · [Original post](https://x.com/socialart_ai/status/2131398030297383125) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Swap a comic character

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/0a735fd1-399502.jpg" alt="Swap a comic character" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
三毛猫の事務員と青いペンギン。関西弁。4コマで最後にオチ
```

</details>

By [@yukky_lucky_3](https://x.com/yukky_lucky_3) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-757.md) (CC-BY-4.0) · [Original post](https://x.com/yukky_lucky_3/status/2131550207108399502) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Six matching stickers

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/5e289aa2-595188.jpg" alt="Six matching stickers" width="420">

`transparent`

<details>
<summary><b>📋 Prompt</b></summary>

```text
Die-cut sticker sheet, six glossy stickers of one person, white border, charcoal background, one red accent, keep the face identical.
```

</details>

By [@officialvikinga](https://x.com/officialvikinga) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-817.md) (CC-BY-4.0) · [Original post](https://x.com/officialvikinga/status/2131587248617595188) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

## Quick navigation

- [🧩 Layer decomposition](categories/layers.md) - All 79 cases in this category →
- [🫧 Transparent PNG & stickers](categories/transparent.md) - All 48 cases in this category →
- [🔤 Editable SVG, typography & HEX](categories/svg-typography.md) - All 80 cases in this category →
- [🎯 Precision editing & masks](categories/editing.md) - All 99 cases in this category →
- [🧑‍🎨 Characters & multi-reference consistency](categories/character.md) - All 36 cases in this category →
- [🖼️ Posters & editorial](categories/posters.md) - All 35 cases in this category →
- [🛍️ Product & e-commerce](categories/product.md) - All 33 cases in this category →
- [📊 Infographics, UI & diagrams](categories/infographics-ui.md) - All 48 cases in this category →
- [📷 Photography & portraits](categories/photography.md) - All 94 cases in this category →
- [🧊 3D, isometric & illustration](categories/illustration-3d.md) - All 29 cases in this category →
- [🎮 Game assets & Live2D](categories/game-assets.md) - All 18 cases in this category →
- [💬 Comics & storyboards](categories/comics.md) - All 35 cases in this category →
- [🔭 8K & upscaling](categories/upscale-8k.md) - All 8 cases in this category →
- [✨ More cases](categories/other.md) - All 32 cases in this category →

## Sources & credits

| Repository | License | Mode | Cases |
|---|---|---|---|
| [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts) | MIT | full | 10 / 0 |
| [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts) | MIT | full | 24 / 0 |
| [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts) | MIT | full | 75 / 0 |
| [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts) | CC-BY-4.0 | full | 113 / 0 |
| [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library) | CC-BY-4.0 | full | 96 / 0 |
| [RaphaelAI-OpenLab/awesome-nano-banana-3-prompts](https://github.com/RaphaelAI-OpenLab/awesome-nano-banana-3-prompts) | MIT (own templates only) | full + link-only | 8 / 15 |
| [plykitai/awesome-nano-banana-3-prompts](https://github.com/plykitai/awesome-nano-banana-3-prompts) | MIT (own blueprints only) | full + link-only | 10 / 4 |
| [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts) | none (repo) / CC-BY-4.0 + Apache-2.0 (Google docs) | full + link-only | 63 / 8 |
| [ailingqu/awesome-nano-banana-3-prompts](https://github.com/ailingqu/awesome-nano-banana-3-prompts) | MIT (code only) | link-only | 0 / 37 |
| [GPTProto/awesome-nano-banana-3-prompts](https://github.com/GPTProto/awesome-nano-banana-3-prompts) | MIT (curation only) | link-only | 0 / 33 |
| [BeatAPI/awesome-nano-banana-3-prompts](https://github.com/BeatAPI/awesome-nano-banana-3-prompts) | MIT tooling + CC BY 4.0 captions; third-party prompts retain rights | link-only | 0 / 133 |
| [freebeatfit/awesome-nano-banana-3-prompts](https://github.com/freebeatfit/awesome-nano-banana-3-prompts) | MIT (code only) | link-only | 0 |
| [evalcases/awesome-nano-banana-3-cases](https://github.com/evalcases/awesome-nano-banana-3-cases) | none | link-only | 0 / 36 |
| [kibovrwa/nano-banana-3-prompts](https://github.com/kibovrwa/nano-banana-3-prompts) | none | link-only | 0 / 4 |
| [neshath/nano-banana-3-prompts](https://github.com/neshath/nano-banana-3-prompts) | none | link-only | 0 / 5 |
| [songtianlun/awesome-prompts](https://github.com/songtianlun/awesome-prompts) | MIT | full | 0 |
| [CoderLim/awesome-nano-banana-3-prompts](https://github.com/CoderLim/awesome-nano-banana-3-prompts) | MIT (third-party excluded) | watched | 0 |
| [sqwu/awesome-nano-banana-3](https://github.com/sqwu/awesome-nano-banana-3) | MIT (content belongs to original authors) | watched | 0 |

_Counts: full / link-only, by primary source. Duplicates found in several libraries are merged into one case and credited under "Also in" in data/prompts.json._

## How it works

`scripts/sync.py` clones every source in [`sources.yml`](sources.yml), parses it with a per-source parser, dedupes by post id, normalized prompt text and near-duplicate similarity, merges the best metadata from every copy, and only ever **adds** new cases. The [sync workflow](.github/workflows/sync.yml) runs daily at 09:00 Beijing time (01:00 UTC). Data lives in [`data/prompts.json`](data/prompts.json).

## License

Code and curation: [MIT](LICENSE). Every entry keeps its source license and attribution (shown on each card). Link-only entries contain only our own titles/descriptions and links. Creators who want a case credited differently or removed: open an issue - we add it to `data/removed.json` and it will never be re-imported.

Nano Banana and Gemini are trademarks of Google LLC. This project is not affiliated with Google.
