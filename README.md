# Awesome Nano Banana 3 Prompts

**English** · [简体中文](README_zh.md)

[![Cases](https://img.shields.io/badge/cases-756-FACC15)](data/prompts.json) [![Sync](https://github.com/xianyu110/awesome-nano-banana-3-prompts/actions/workflows/sync.yml/badge.svg)](https://github.com/xianyu110/awesome-nano-banana-3-prompts/actions/workflows/sync.yml) [![Model](https://img.shields.io/badge/model-gemini--nano--banana--3-4285F4)](https://norcanvas.com) [![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

A curated, auto-updated collection of the best **Nano Banana 3** (Google `gemini-nano-banana-3`, released 2026-12-08) prompts and cases, merged from every public NB3 prompt library on GitHub - deduplicated, categorized and credited. A GitHub Action pulls new cases from each source every day.

> 🍌 **Try any prompt on [Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)** - an infinite canvas for AI images with Nano Banana 3 (1K-8K, layers, transparent PNG) built in. Browse 3,700+ more prompts in the [Nor Canvas prompt library](https://norcanvas.com/prompts?utm_source=github&utm_medium=awesome-nano-banana-3-prompts).

_756 cases · 448 with full prompts · 16 sources · updated 2026-12-14_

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
| [🧩 Layer decomposition](categories/layers.md) | 84 |
| [🫧 Transparent PNG & stickers](categories/transparent.md) | 48 |
| [🔤 Editable SVG, typography & HEX](categories/svg-typography.md) | 91 |
| [🎯 Precision editing & masks](categories/editing.md) | 101 |
| [🧑‍🎨 Characters & multi-reference consistency](categories/character.md) | 40 |
| [🖼️ Posters & editorial](categories/posters.md) | 38 |
| [🛍️ Product & e-commerce](categories/product.md) | 36 |
| [📊 Infographics, UI & diagrams](categories/infographics-ui.md) | 60 |
| [📷 Photography & portraits](categories/photography.md) | 118 |
| [🧊 3D, isometric & illustration](categories/illustration-3d.md) | 32 |
| [🎮 Game assets & Live2D](categories/game-assets.md) | 21 |
| [💬 Comics & storyboards](categories/comics.md) | 37 |
| [🔭 8K & upscaling](categories/upscale-8k.md) | 8 |
| [✨ More cases](categories/other.md) | 42 |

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

### Structured phone portrait

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/e07af5c4-693458.jpg" alt="Structured phone portrait" width="420">

`hex-lock` `layers` `text-render`

<details>
<summary><b>📋 Prompt</b></summary>

```text
{
  "image_type": "Ultra-photorealistic close-up smartphone beauty selfie captured indoors against a minimal pale wall, authentic social media lifestyle photography featuring detailed facial features, voluminous layered brunette hair, realistic skin texture, soft natural daylight and subtle consumer-camera processing.",
  "aspect_ratio": "9:16 vertical",
  "resolution": "1080x1920",
  "reference_instructions": {
    "primary_goal": "Recreate the reference photograph as closely as possible, preserving the original facial appearance, hairstyle, pose, camera perspective, clothing construction, lighting, background and color grading.",
    "clothing_modification": "Replace the original black lace underlayer with clean white lace while keeping the light heather-gray ribbed outer top completely unchanged.",
    "preservation": "Apart from recoloring the black lace to white and removing any visible text or interface elements, maintain all other visual characteristics of the original photograph."
  },
  "subject": {
    "description": "Young adult woman with warm golden-olive skin, exceptionally thick layered brunette hair with subtle caramel highlights, defined feminine facial features and a naturally composed appearance, taking an intimate close-range smartphone selfie.",
    "face": {
      "shape": "Soft elongated oval face with naturally prominent cheekbones, a gently tapered jawline and a softly rounded chin.",
      "eyes": "Almond-shaped deep chocolate-brown eyes with warm undertones, realistic natural catchlights and relaxed upper eyelids.",
      "eye_shape": "Slightly elongated almond-shaped eyes with subtly lifted outer corners and naturally defined lower eyelids.",
      "eyebrows": "Thick dark brown eyebrows with softly angular arches, naturally feathered inner edges, gently tapered outer ends and individually visible hairs.",
      "nose": "Slim straight nose with a naturally defined bridge, softly rounded tip and delicate highlights along the nose bridge.",
      "lips": "Full naturally shaped lips with a pronounced Cupid's bow, slightly fuller lower lip, muted rose-pink coloring and a glossy moisturized finish.",
      "expression": "Calm, composed and slightly serious expression with gently pursed closed lips, relaxed facial muscles and confident direct eye contact.",
      "skin": "Warm medium golden-olive complexion with realistic visible pores, delicate freckles, subtle natural imperfections and authentic tonal variations.",
      "beauty_marks": "Small subtle brown beauty mark on the cheek on the right side of the image, positioned below the outer corner of the eye.",
      "cheeks": "Soft natural peach-rose flush across the upper cheeks with gently defined cheekbone contours.",
      "facial_details": "Natural facial asymmetry, realistic under-eye texture, subtle fine lines, delicate skin grain and natural illumination across the forehead, cheeks and nose.",
      "critical_requirement": "Preserve the original facial proportions, dark brown eyes, natural cheek contours, small beauty mark and relaxed closed-mouth expression. Avoid excessive facial smoothing, exaggerated facial features or artificial beauty-filter effects."
    },
    "makeup": {
      "style": "Polished understated soft-glam makeup with natural warm tones and a fresh luminous finish.",
      "foundation": "Light-to-medium coverage warm olive-toned foundation that preserves visible pores and realistic fine skin texture.",
      "eyebrows": "Naturally groomed dark eyebrows with subtle cosmetic definition and visible individual hairs.",
      "eyeshadow": "Softly blended neutral taupe, muted beige and warm brown eyeshadow.",
      "eyeliner": "Fine dark eyeliner concentrated along the upper lash line, extending into a delicate elongated wing at the outer corners.",
      "eyelashes": "Long naturally curled dark eyelashes with individually defined strands and subtle mascara.",
      "lower_lashes": "Fine natural lower eyelashes with restrained definition.",
      "blush": "Muted warm peach-pink blush blended softly across the upper cheeks and toward the temples.",
      "bronzer": "Subtle natural golden-brown definition around the forehead, temples and cheekbones.",
      "highlighter": "Delicate luminous highlights along the nose bridge, nose tip and upper cheekbones.",
      "lip_makeup": "Soft brownish-rose lip liner blended into natural glossy rose-pink lip color with realistic fine lip texture.",
      "overall_finish": "Fresh, naturally glamorous makeup without heavy contouring, excessive foundation, theatrical false eyelashes or aggressive beauty retouching."
    },
    "hair": {
      "primary_color": "Rich deep chocolate brown.",
      "secondary_colors": [
        "Warm chestnut brown",
        "Muted caramel brown",
        "Soft golden-brown highlights",
        "Subtle sandy-brown face-framing highlights"
      ],
      "root_color": "Deep natural espresso-brown roots.",
      "length": "Long hair extending below the chest and beyond portions of the lower image boundary.",
      "texture": "Exceptionally thick, smooth and silky hair with large flowing S-shaped waves, loose bends and softly curled layered ends.",
      "hairstyle": "Voluminous layered brunette blowout with long curtain-style face-framing sections and substantial natural volume around the crown.",
      "parting": "Slightly off-center natural part with gently lifted roots and irregular hair placement.",
      "crown": "Thick elevated hair at the top of the head, forming a softly rounded voluminous silhouette that approaches and partially extends beyond the upper frame boundary.",
      "face_framing": {
        "left_side_in_image": "Broad sweeping brunette section with subtle caramel highlights curves around the temple, partially covers the outer cheek and continues downward into the layered hair.",
        "right_side_in_image": "Prominent smooth face-framing section with a narrow warm caramel-blonde highlight follows the outer edge of the forehead and cheek before curling inward near the jawline."
      },
      "left_side_in_image": "Large voluminous section of dark brown hair cascades over the shoulder, with multiple overlapping curved layers extending diagonally across the upper torso.",
      "right_side_in_image": "Thick smooth brunette hair falls naturally over the shoulder and sweeps outward toward the right image boundary, revealing subtle warm brown highlights.",
      "lower_layers": "Long layered sections form irregular inward and outward bends, creating realistic overlapping curves and natural dimensional volume.",
      "highlights": "Delicate caramel and sandy-brown highlighted strands concentrated around the face and distributed subtly throughout the longer brunette sections.",
      "shine": "Natural satin-like daylight reflections following the curvature of individual hair strands without appearing artificially glossy.",
      "details": "Individually visible fine hairs, realistic layered density, natural flyaways, irregular strand placement, subtle natural frizz and deep dimensional shadows between overlapping hair sections.",
      "critical_requirement": "Preserve the original luxurious layered brunette blowout, subtle off-center part, lifted crown, long face-framing sections and caramel highlights. Avoid uniform synthetic curls, excessively blonde hair, flat straight hair or an artificial wig appearance."
    },
    "skin_details": {
      "complexion": "Natural warm golden-olive skin with balanced peach and subtle bronze undertones.",
      "shoulders": "Naturally smooth shoulders with delicate pores, subtle tonal variation and realistic fine skin texture.",
      "finish": "Natural matte-to-satin complexion with restrained luminous highlights.",
      "imperfections": "Small natural beauty marks, subtle skin grain and realistic variations in pigmentation.",
      "critical_requirement": "Do not lighten, darken or otherwise alter the original skin complexion when recoloring the black lace underlayer."
    }
  },
  "clothing": {
    "garment": "Light heather-gray ribbed button-front camisole layered over a delicate white lace-trimmed undergarment.",
    "outer_top": {
      "type": "Fitted sleeveless ribbed Henley-style camisole.",
      "primary_color": "Original light heather gray with subtle cool silver-gray undertones.",
      "color_reference": "#C7C9CB",
      "neckline": "Low gently curved neckline with a central button-front opening.",
      "straps": "Narrow light-gray shoulder straps made from matching ribbed fabric, partially concealed beneath the long brunette hair.",
      "construction": "Soft fitted camisole with a narrow stitched central button placket and clean curved neckline edging.",
      "buttons": {
        "type": "Small round pale gray-white clothing buttons.",
        "placement": "Arranged vertically along the narrow center-front placket.",
        "visibility": "Several small buttons and corresponding stitched buttonholes are visible near the lower-center portion of the photograph.",
        "details": "Realistic button construction, subtle fabric stitching and physically plausible attachment."
      },
      "styling": "Upper section of the button-front opening remains naturally unfastened, allowing the white lace underlayer to be visible along the neckline.",
      "fabric": {
        "material": "Soft fine-ribbed stretch cotton jersey.",
        "texture": "Numerous closely spaced vertical knitted ribs with fine gray-and-white heathered fibers.",
        "finish": "Matte fabric with subtle natural daylight reflections, delicate textile grain and realistic elasticity."
      },
      "fit": "Naturally fitted silhouette with realistic fabric tension and subtle natural folds.",
      "details": "Clean minimalist garment construction without printed graphics, logos, lettering or decorative branding.",
      "critical_requirement": "Keep the original light heather-gray ribbed camisole completely unchanged in color, neckline, strap thickness, button placement, material texture, construction and fit."
    },
    "lace_underlayer": {
      "type": "Delicate white floral lace-trimmed undergarment visible beneath the gray camisole.",
      "original_color": "Black.",
      "new_color": "Clean soft ivory-white with subtle neutral-white highlights.",
      "color_reference": "#F8F7F4",
      "lace_pattern": "Intricate miniature floral lace motifs composed of delicate overlapping embroidered petals, fine threads and irregular scalloped edges.",
      "edge_design": "Soft scalloped floral lace border following the exact original neckline shape.",
      "placement": "Visible immediately above the gray camisole neckline on both sides of the central button-front opening.",
      "left_side_in_image": "Small section of white floral lace partially concealed beneath overlapping brunette hair strands.",
      "right_side_in_image": "More prominent section of white scalloped floral lace visible along the upper edge of the gray camisole.",
      "material": "Fine embroidered textile with realistic individual lace fibers, subtle raised floral details and natural layered construction.",
      "fabric_behavior": "Natural material tension and physically plausible contact with the outer gray garment, preserving the original coverage and positioning.",
      "lighting_behavior": "Soft white daylight reflections across the raised embroidered threads, with subtle pale-gray shadows between the intricate floral lace details.",
      "critical_requirement": "Replace every visible black lace section with clean white lace. Preserve the exact original floral pattern, scalloped edges, placement, construction, coverage and textile detail. Do not replace the lace with plain white fabric."
    },
    "global_clothing_instruction": "The finished outfit must be a light heather-gray ribbed camisole with a white floral lace underlayer. Only the original black lace material should be recolored. Keep the gray outer garment, physical clothing buttons and original fabric construction unchanged."
  },
  "accessories": {
    "jewelry": "No prominent visible jewelry, necklace, earrings or bracelets.",
    "other": "No sunglasses, hat, hair accessories or additional decorative objects.",
    "critical_requirement": "Maintain the original minimalist styling without adding accessories that are absent from the reference."
  },
  "pose": {
    "body_position": "Standing or sitting close to the smartphone camera, upper torso angled subtly toward the right side of the photograph.",
    "torso": "Relaxed naturally upright posture with a gentle rotation toward the camera.",
    "head_position": "Head tilted subtly toward the left side of the image, with the face turned slightly into a natural three-quarter angle.",
    "chin": "Chin lowered very slightly, producing a relaxed and composed facial angle.",
    "gaze": "Looking directly into the smartphone camera lens with softly relaxed eyelids.",
    "shoulders": "Naturally relaxed and asymmetrical shoulders, with the shoulder on the left side of the photograph positioned slightly closer to the camera.",
    "left_arm_in_image": "Upper arm extends naturally downward and outside the left frame boundary.",
    "right_arm_in_image": "Mostly concealed by the voluminous hair and close portrait framing.",
    "hands": "Both hands remain outside the visible frame.",
    "facial_gesture": "Gently pursed glossy lips with a neutral, relaxed and confident expression.",
    "overall_feeling": "Effortless intimate beauty selfie with natural body language and a softly posed appearance rather than rigid professional posing."
  },
  "environment": {
    "location": "Simple residential indoor space with an understated pale neutral wall.",
    "background": {
      "wall_color": "Soft cool off-white with subtle pale blue-gray undertones.",
      "material": "Smooth matte painted plaster.",
      "texture": "Very subtle natural surface texture and slight tonal variation.",
      "appearance": "Clean uninterrupted neutral background with no visible furniture, decorations, household objects or prominent architectural features.",
      "left_side": "Small section of pale wall visible behind the voluminous brunette hair and exposed shoulder.",
      "upper_background": "Narrow pale wall area surrounding the upper silhouette of the hair.",
      "right_side": "Small area of softly illuminated cool-white wall visible beside the darker brunette hair."
    },
    "background_depth": "Subject appears relatively close to the wall, creating minimal visible environmental depth.",
    "people": "No additional people visible.",
    "decorations": "No framed pictures, plants, mirrors, windows or distracting decorative objects.",
    "atmosphere": "Quiet, clean and naturally illuminated indoor environment that allows the subject's face, layered hair and gray-and-white outfit to remain the primary visual focus.",
    "critical_requirement": "Preserve the original simple pale wall background. Do not introduce a bedroom scene, luxury interior, studio backdrop or additional furnishings."
  },
  "composition": {
    "aspect_ratio": "Native vertical 9:16 portrait.",
    "canvas_dimensions": "1080 pixels wide by 1920 pixels tall.",
    "framing": "Extremely close vertical beauty portrait extending from the partially cropped crown of the hairstyle to the upper torso.",
    "subject_placement": "Woman occupies nearly the entire photograph, with her face positioned prominently in the upper-middle portion of the image.",
    "face_placement": "Face centered approximately 48 percent across the frame and 31 percent down from the top.",
    "headroom": "Almost no headroom, with the voluminous hair naturally touching and partially extending beyond the upper image boundary.",
    "camera_angle": "Close-range frontal smartphone perspective from approximately eye level or slightly above, with a subtle diagonal angle.",
    "camera_distance": "Approximately 35 to 55 centimeters from the subject's face.",
    "perspective": "Authentic close-range smartphone perspective with natural facial proportions and very subtle foreground enlargement.",
    "foreground": "Long overlapping brunette hair sections, gray ribbed camisole, white floral lace edging and visible center-front clothing buttons.",
    "middle_ground": "Subject's face, dark brown eyes, glossy rose-pink lips, naturally defined eyebrows and caramel-highlighted face-framing hair.",
    "background": "Minimal pale cool-white wall visible through narrow gaps around the subject.",
    "cropping": {
      "top": "Upper portion of the voluminous hairstyle is naturally cropped.",
      "left": "Shoulder, upper arm and several loose hair strands extend beyond the boundary.",
      "right": "Long layered brunette hair extends beyond the image edge.",
      "bottom": "Gray camisole and white lace underlayer continue naturally beyond the lower boundary."
    },
    "visual_structure": "Soft diagonal lines created by the tilted face, sweeping layered hair, gently curved neckline and overlapping loose hair sections.",
    "visual_balance": "Warm illuminated facial tones and rich brunette hair contrast naturally against the cool light-gray fabric, white lace and pale neutral wall.",
    "depth_of_field": "Natural smartphone focus with crisp facial details, clearly visible hair strands and recognizable clothing texture. The plain wall remains naturally unobtrusive without exaggerated artificial blur.",
    "orientation": "Authentic handheld vertical social media selfie composition with natural asymmetry and close intimate framing.",
    "critical_requirement": "Preserve the exact original native 9:16 composition, tight framing, facial scale, partially cropped hairstyle, subtle diagonal head angle and overlapping hair placement. Do not zoom out, add excessive headroom or convert the image into a wider portrait."
  },
  "lighting": {
    "primary_source": "Soft natural daylight entering through an unseen nearby window.",
    "secondary_source": "Subtle reflected ambient daylight bouncing naturally from the pale surrounding walls.",
    "direction": "Broad directional illumination arriving from the front and upper-left side of the photograph.",
    "quality": "Soft but directional natural daylight with gentle shadow transitions, realistic skin reflections and natural dimensional contrast.",
    "facial_lighting": "Warm-neutral daylight illuminates the forehead, eyes, cheeks, nose and lips, revealing realistic skin texture and subtle cosmetic details.",
    "forehead_lighting": "Broad soft illumination across the forehead, with gentle shadows near the roots and sweeping face-framing hair.",
    "eye_lighting": "Small realistic window-shaped catchlights in the dark brown irises, preserving authentic pupil and iris texture.",
    "nose_lighting": "Delicate natural highlight along the bridge and rounded tip of the nose.",
    "cheek_lighting": "Soft warm daylight reveals subtle peach-pink blush, realistic pores and the small natural beauty mark.",
    "lip_lighting": "Fine natural specular reflections across the glossy rose-pink lips without exaggerated artificial shine.",
    "hair_lighting": "Elongated soft daylight reflections follow the smooth curved brunette strands and subtle caramel highlights.",
    "hair_shadows": "Deep natural espresso-brown shadows between the overlapping layers, creating authentic volume and realistic hair density.",
    "skin_lighting": "Soft warm illumination across the exposed shoulders, neck and collarbones, with realistic shadows created by the surrounding hair.",
    "gray_top_lighting": "Cool-neutral daylight preserves the original light-gray heathered coloration and fine vertical ribbed textile texture.",
    "white_lace_lighting": "Soft neutral-white highlights reveal the delicate floral lace fibers, scalloped edges and dimensional embroidery without overexposing the material.",
    "background_lighting": "Even subdued cool-white ambient illumination across the plain wall, providing a clean contrast against the warm complexion and brunette hair.",
    "shadow_behavior": "Physically realistic soft shadows beneath the chin, beside the nose, around the neckline and between the overlapping hair layers.",
    "exposure": "Naturally balanced smartphone exposure with correctly illuminated facial features, preserved skin texture and detailed hair shadows.",
    "white_balance": "Natural neutral daylight balance combining warm golden-olive skin tones with cool-gray clothing and pale neutral architectural surfaces.",
    "critical_requirement": "Preserve the original photograph's lighting direction, intensity, exposure, facial highlights, hair shadows and white balance completely. Recoloring the black lace to white must not change the illumination, skin complexion, gray camisole or surrounding background."
  },
  "camera_settings": {
    "device": "Modern premium iPhone-style smartphone front-facing camera.",
    "capture_method": "Handheld close-range vertical beauty selfie.",
    "capture_orientation": "Native full-screen 9:16 vertical smartphone orientation.",
    "focal_length_equivalent": "Approximately 24-28mm wide-angle lens.",
    "aperture_equivalent": "Approximately f/2.0-f/2.4.",
    "iso": "Low-to-moderate ISO appropriate for naturally illuminated indoor photography.",
    "focus": "Automatic smartphone autofocus prioritizing the subject's eyes and facial features.",
    "sharpness": "Naturally crisp smartphone detail around the eyelashes, eyebrows, facial pores, individual hair strands and fine ribbed clothing texture.",
    "dynamic_range": "Realistic consumer smartphone dynamic range with preserved soft facial highlights and deep dimensional hair shadows.",
    "image_texture": "Clean digital smartphone rendering with subtle JPEG compression, fine natural detail and authentic computational photography.",
    "resolution_character": "High-quality casually uploaded social media selfie rather than a pristine professional full-frame beauty portrait.",
    "processing": "Minimal automatic exposure and white-balance correction without aggressive beauty processing, excessive HDR or artificial portrait-mode background blur."
  },
  "color_grading": {
    "style": "Natural polished smartphone beauty photography with warm realistic skin tones, dimensional brunette hair and cool neutral clothing colors.",
    "palette": [
      "Warm golden-olive skin tones",
      "Subtle peach and rosy facial undertones",
      "Glossy muted rose-pink lips",
      "Deep chocolate-brown eyes",
      "Rich espresso-brown hair roots",
      "Warm chestnut-brown hair",
      "Soft caramel-brown highlights",
      "Muted sandy-brown face-framing strands",
      "Light heather-gray ribbed camisole",
      "Clean soft ivory-white floral lace",
      "Subtle pale-gray lace shadows",
      "Small pale gray-white clothing buttons",
      "Cool off-white wall",
      "Subtle pale blue-gray background undertones"
    ],
    "contrast": "Medium natural contrast between the softly illuminated face, rich dark brunette hair and light neutral surroundings.",
    "saturation": "Moderate natural saturation, preserving realistic warm complexion tones and restrained clothing colors.",
    "highlights": "Soft luminous neutral-warm facial highlights, delicate glossy lip reflections and natural sheen across individual brunette hair strands.",
    "shadows": "Deep chocolate-brown hair shadows and soft neutral-gray shadows with realistic texture retention.",
    "skin_tones": "Natural warm golden-olive complexion with balanced peach and subtle bronze undertones, avoiding excessive orange coloration.",
    "hair_tones": "Rich multidimensional brunette coloring with restrained caramel highlights and natural dark roots.",
    "processing": "Minimal stylized editing, no cinematic LUT, no vintage film filter, no artificial film grain, no excessive HDR and no heavy beauty retouching.",
    "critical_requirement": "Maintain the original photograph's overall color grading completely. Replace black with white exclusively within the visible floral lace underlayer. The gray ribbed outer top must retain its original cool heather-gray coloration."
  },
}
```

</details>

By [@filipugc](https://x.com/filipugc) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-930.md) (CC-BY-4.0) · [Original post](https://x.com/filipugc/status/2131714330068693458) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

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

### Relight a portrait with the cursor

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/603b97fac3.jpg" alt="Relight a portrait with the cursor" width="420">

`depth-relight` `layers` `transparent`

<details>
<summary><b>📋 Prompt</b></summary>

```text
Decompose this image into 5 separate full-canvas registered layers, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer). Return one image per layer, in this order: (1) the clean, fully inpainted studio background with the woman and all fabric removed; (2) only the long hair that falls behind her shoulders and back, completed where her body hid it, on a transparent background; (3) the woman herself with her face, the hair close to her head, neck, shoulders, both arms, the opaque black velvet gown with its silver crystal embroidery, stockinged legs and heels, with every sheer organza piece removed and everything behind it completed, on a transparent background; (4) only the sheer smoke-grey organza: both off-shoulder sleeves, the side drape and the trailing train, truly semi-transparent, on a transparent background; (5) only the long loose hair that falls in front of her body on the left side of the picture, with its fine flyaway strands, on a transparent background.
```

</details>

By [@Druchiii](https://github.com/Druchiii) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1097.md) (CC-BY-4.0) · [Original post](https://github.com/Druchiii/one-image-alive) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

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

## Latest additions

### Abstractions in pictures

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/ad46965f80.jpg" alt="Abstractions in pictures" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
Without using the following text, create a 16K photo resolution slopcore metamaximalist image that exemplifies and fully describes 'LLMs are wasting trillions of tokens on useless abstractions'
```

</details>

By [@hanaponodata](https://x.com/hanaponodata) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1052.md) (CC-BY-4.0) · [Original post](https://x.com/hanaponodata/status/2132240089338261545) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Four-brand grid

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/601ce36a53.jpg" alt="Four-brand grid" width="420">

`layers` `multi-ref` `svg`

<details>
<summary><b>📋 Prompt</b></summary>

```text
2x2 grid, 16:9, do this for fortune 500 brands: INPUT: PHOTO

// ========================================================
// 1. ANALYZE THE UPLOADED PHOTO
// ========================================================

S = analyze(PHOTO)

SUBJECT = {
    hero          : identify_primary_subject(S),
    category      : infer_subject_category(S),
    silhouette    : extract_most_recognizable_outer_shape(S.hero),
    pose          : infer_pose_orientation_and_motion(S.hero),
    identity      : rank_identity_critical_features(S.hero),
    geometry      : decompose_into_major_planes_and_axes(S.hero),
    context       : infer_scene_topic_function_and_meaning(S),
    secondary     : identify_meaningful_secondary_elements(S),
    trajectory    : infer_direction_growth_motion_or_goal(S),
    concepts      : extract_4_to_8_visual_concepts_from(S),
    palette       : extract_characteristic_colors(S)
}

// ========================================================
// 2. MASTER STYLE
// ========================================================

STYLE = {
    <retro_futurist_progress_poster>

    MEDIUM:
    Mid-century modernist science poster +
    retro-futurist editorial illustration +
    geometric screenprint +
    atomic-age educational diagram.

    PALETTE:
    deep navy,
    burnt orange,
    golden yellow,
    muted teal,
    cream,
    occasional brick red.

    GEOMETRY:
    angular faceted figures,
    long directional wedges,
    polygonal anatomy,
    sweeping arcs,
    circular orbital structures,
    radial diagrams.

    LINEWORK:
    thin technical rules,
    orbital paths,
    grid lines,
    geometric construction marks,
    precise diagram connectors.

    PRINT:
    slightly aged offset/screenprint texture,
    subtle ink grain,
    warm cream paper.

    MOOD:
    aspirational,
    intellectual,
    cosmic,
    energetic,
    visionary,
    educational,
    monumental.

    </retro_futurist_progress_poster>
}

// ========================================================
// 3. CORE TRANSFORMATION
// ========================================================

TRANSFORM {

    - Convert the uploaded subject into a bold geometric
      retro-futurist illustration.

    - Preserve recognizable identity, pose, orientation,
      and major proportions.

    - Replace photorealistic anatomy, surfaces, machinery,
      architecture, or organic texture with faceted polygonal planes.

    - Simplify curved forms into strong angular segments,
      tapered wedges, and graphic color blocks.

    - Use the PHOTO's actual gesture or directional structure
      to determine the poster's movement.

    - Make the subject feel like it is advancing toward,
      reaching toward, emerging from, orbiting, building,
      discovering, transforming, or interacting with
      a larger symbolic system when supported by the image.

    - Do not force running, athletics, space travel,
      or human anatomy onto unrelated inputs.

}

// ========================================================
// 4. GEOMETRIC SUBJECT CONSTRUCTION
// ========================================================

HERO = rebuild(
    SUBJECT.hero,

    using=[
        "triangular planes",
        "trapezoidal masses",
        "long tapered shapes",
        "sharp angular joints",
        "large flat color facets",
        "minimal internal shading"
    ],

    preserve=[
        SUBJECT.silhouette,
        SUBJECT.pose,
        SUBJECT.identity
    ]
)

SHADING = {
    method:
        "adjacent flat color planes instead of smooth gradients",

    logic:
        "dark plane / mid plane / warm highlight plane",

    detail:
        "graphic rather than realistic"
}

// ========================================================
// 5. DIRECTIONAL ENERGY SYSTEM
// ========================================================

VECTOR = infer_primary_direction(
    from=[
        SUBJECT.pose,
        SUBJECT.trajectory,
        SUBJECT.geometry,
        scene_flow(S)
    ]
)

Create:

    - long diagonal ribbons
    - directional wedges
    - sweeping arrows
    - trailing geometric paths
    - curved orbit lines
    - forward-pointing forms

aligned with VECTOR.

RULE:
    motion graphics must grow from the PHOTO's composition,
    not from a fixed template.

// ========================================================
// 6. SYMBOLIC DIAGRAM FIELD
// ========================================================

SYMBOLS = derive(
    from=SUBJECT.concepts,

    format="simple line icons and pictograms",

    count="approximately 8–20 total",

    examples_of_logic=[
        "tools from the subject",
        "environmental motifs",
        "related activities",
        "functional components",
        "natural symbols",
        "knowledge symbols",
        "process stages",
        "objects already visible in PHOTO",
        "abstract concepts inferred from the PHOTO"
    ],

    forbid=[
        "random science icons",
        "generic fitness symbols",
        "generic rockets",
        "generic planets",
        "unrelated educational imagery"
    ]
)

Render SYMBOLS as:
    cream or light line-art pictograms,
    extremely simplified,
    consistent stroke weight,
    screenprint-friendly.

// ========================================================
// 7. EMBEDDED ICONOGRAPHY
// ========================================================

Select suitable large surfaces on HERO.

If broad surface exists:

    embed(
        SYMBOLS,
        into=surface,
        mode="flat decorative pictogram field"
    )

Possible regions:
    clothing,
    armor,
    body panels,
    vehicle panels,
    architecture,
    product surfaces,
    broad natural forms.

RULE:
    icons should appear intentionally integrated,
    like symbolic textile, mural, diagram, or printed ornament.

Do not:
    plaster icons across faces,
    eyes,
    essential identity features,
    fragile details.

// ========================================================
// 8. BACKGROUND COSMIC / DIAGRAM SYSTEM
// ========================================================

BACKGROUND = construct(
    from=SUBJECT.context,

    using=[
        "large circular diagrams",
        "orbital paths",
        "radial targets",
        "sunburst forms",
        "constellation-like nodes",
        "fine technical grids",
        "long sweeping curves",
        "small stars or dots only when compositionally useful"
    ]
)

IMPORTANT:
    These are abstract diagram devices,
    not automatically literal astronomy.

For non-space subjects:
    reinterpret circles as:
        systems,
        cycles,
        networks,
        stages,
        targets,
        fields,
        radiating influence,
        conceptual focus.

// ========================================================
// 9. SYMBOLIC DESTINATION / FOCAL GOAL
// ========================================================

FOCAL_GOAL = derive(
    from=SUBJECT.trajectory,

    form=[
        "radiant circle",
        "concentric target",
        "geometric opening",
        "bright focal node",
        "large symbolic disc"
    ],

    placement=
        "ahead of the subject along the dominant vector"
)

Use:
    cream → yellow → orange concentric layers,
    fine radial lines,
    bright center.

Optional:
    one major arrow may point toward FOCAL_GOAL.

RULE:
    the destination symbolizes the PHOTO's inferred
    action, purpose, transformation, or visual emphasis.

// ========================================================
// 10. SUBJECT-ADAPTIVE LOGIC
// ========================================================

if person(SUBJECT):
    preserve(
        "pose, hair silhouette, clothing shape, face readability"
    )
    convert(
        "body and clothing into angular geometric planes"
    )

if animal(SUBJECT):
    preserve(
        "species silhouette, head, limbs, wings, tail, markings"
    )
    convert(
        "anatomy into elegant faceted graphic forms"
    )

if vehicle_or_machine(SUBJECT):
    preserve(
        "body profile, wheels, cockpit, major mechanical identity"
    )
    convert(
        "panels into geometric color facets and technical diagram language"
    )

if architecture(SUBJECT):
    preserve(
        "facade, roofline, structural massing"
    )
    reinterpret(
        "building as monumental geometric protagonist"
    )

if product_or_object(SUBJECT):
    preserve(
        "recognizable silhouette and functional components"
    )
    elevate(
        "object into symbolic modernist hero form"
    )

if landscape(SUBJECT):
    select(
        "one dominant terrain or natural feature as the hero"
    )
    convert(
        "terrain into large angular planes and sweeping directional ribbons"
    )

if abstract(SUBJECT):
    derive(
        hero_from="dominant visual mass, direction, and shape rhythm"
    )

// ========================================================
// 11. SECONDARY STORY BANDS
// ========================================================

Use long diagonal or curved graphic bands
through the lower or peripheral composition.

Fill selectively with small subject-relevant icons.

Examples of conceptual roles:
    origin,
    process,
    environment,
    tools,
    knowledge,
    milestones,
    consequences,
    future direction.

RULE:
    treat these as visual storytelling strips,
    not decorative clutter.

// ========================================================
// 12. COLOR LOGIC
// ========================================================

PALETTE = adapt(
    SUBJECT.palette,

    into={
        dark        : deep navy / blue-black,
        hot         : burnt orange / vermilion,
        warm        : golden yellow,
        cool        : muted teal,
        light       : warm cream,
        secondary   : earthy brown-red
    }
)

RULES:

    - use large flat color fields
    - alternate warm/cool planes on the hero
    - reserve brightest yellow/orange for key focal energy
    - use navy for structural weight and background depth
    - use cream for negative space and icon linework

Avoid:
    rainbow palettes,
    neon cyberpunk colors,
    smooth digital gradients.

// ========================================================
// 13. COMPOSITION
// ========================================================

COMPOSITION = {

    format:
        vertical editorial poster;

    hero:
        large,
        diagonal or dynamically oriented,
        occupying approximately 45–65% of frame;

    focal_goal:
        upper or forward region;

    background:
        layered diagram fields;

    secondary_bands:
        lower diagonal region;

    balance:
        dense information + large clean cream shapes;

    border:
        thin technical framing lines and geometric corner marks optional.
}

// ========================================================
// 14. PRINT CHARACTER
// ========================================================

PRINT = {

    paper:
        warm ivory / cream,
        subtle tooth;

    ink:
        matte,
        slightly imperfect;

    texture:
        subtle speckle,
        fine grain,
        faint registration irregularity;

    edge:
        crisp graphic silhouettes with tiny analog softness;

    finish:
        vintage educational exhibition print.
}

// ========================================================
// 15. DETAIL HIERARCHY
// ========================================================

DISTANCE_READ:

    1. main subject silhouette
    2. direction of movement
    3. large radiant focal symbol
    4. warm/cool geometric color rhythm

CLOSE_READ:

    5. tiny pictograms
    6. orbital diagrams
    7. technical lines
    8. miniature narrative symbols
    9. print texture

RULE:
    never let micro-detail compete with the hero.

// ========================================================
// 16. UNIVERSAL STYLE RULE
// ========================================================

The uploaded PHOTO determines:

    subject,
    icons,
    pose,
    semantic theme,
    movement,
    supporting symbols,
    environmental references.

The REFERENCE determines only:

    geometric abstraction,
    poster hierarchy,
    scientific-diagram language,
    limited palette,
    symbolic integration,
    dynamic arrows,
    retro-futurist print finish.

Do not inherit literal content from the reference.

// ========================================================
// 17. AVOID
// ========================================================

AVOID = [
    "photorealism",
    "3D rendering",
    "soft painterly shading",
    "generic astronaut imagery",
    "generic rockets",
    "generic planets",
    "generic fitness icons",
    "forcing every subject to run",
    "forcing every subject into human anatomy",
    "random science symbols",
    "modern corporate infographic styling",
    "neon cyberpunk palette",
    "smooth glossy surfaces",
    "icons covering key identity features",
    "decorative arrows with no compositional purpose",
    "tiny detail everywhere",
    "losing the input subject's identity"
]

// ========================================================
// 18. VERIFY
// ========================================================

assert recognizable(SUBJECT)
assert faceted_geometric_transformation()
assert movement_derived_from_photo()
assert icons_are_subject_relevant()
assert diagrams_support_theme()
assert strong_warm_cool_palette()
assert clear_radiant_focal_point()
assert bold_midcentury_poster_hierarchy()
assert analog_print_character()
assert no_reference_specific_content_leakage()
assert works_for_any_uploaded_photo()

RENDER()
```

</details>

By [@Gdgtify](https://x.com/Gdgtify) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1038.md) (CC-BY-4.0) · [Original post](https://x.com/Gdgtify/status/2132028755044380946) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Autumn contact sheet

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/0d2049c2fc.jpg" alt="Autumn contact sheet" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create a highly realistic, Pinterest-style four-panel autumn aesthetic photo collage in a vertical 4:5 layout, divided into four equal photographs with thin, clean white borders. The overall mood should feel cozy, candid, warm, and naturally photographed, with rich autumn colors and realistic textures.

Top Left: A top-down outfit photograph of a person standing on a ground covered with scattered dry autumn leaves, wearing a deep burgundy chunky knitted button-down cardigan, extremely baggy chocolate-brown wide-leg denim jeans with natural fabric folds, and tan suede platform slip-on shoes. A minimal tan leather shoulder bag completes the outfit.

Top Right: A close-up of a hand wearing a burgundy knitted sleeve holding a natural brown cardboard drink carrier over fallen autumn leaves. Inside are a white takeaway coffee cup with a clear burgundy COSTA COFFEE logo, a golden flaky croissant, a white Chanel hand cream egg, and a pretty pink hair claw clip. Keep the arrangement minimal, neat, and realistic. No AirPods, earphones, lip balms, or extra objects.

Bottom Left: A relaxed lifestyle photograph of feet resting on a dark forest-green metal park bench, wearing tan suede platform slippers and cozy Fair Isle knitted socks featuring beautiful autumn-inspired stripes in mustard yellow, burgundy, forest green, cream, and burnt orange. A few naturally scattered dry leaves surround the bench.

Bottom Right: A genuinely photorealistic autumn woodland park pathway, photographed like a professional travel photograph. A quiet walking trail stretches into the distance, surrounded by tall mature trees with golden yellow, burnt orange, and muted brown foliage. Natural fallen leaves cover the pathway, with a subtle black vintage park lamp and wooden railing along the side. Soft overcast daylight, realistic depth, natural shadows, and authentic outdoor photography. Avoid artificial-looking trees, exaggerated colors, fantasy effects, or illustration styles.

Overall aesthetic: Authentic autumn lifestyle photography, warm earthy color grading, burgundy and chocolate-brown tones, natural daylight, subtle film grain, realistic fabric textures, candid Pinterest moodboard aesthetic. All four panels should look like separate real photographs taken during the same cozy autumn day.

No giant decorative maple leaf in the centre, no floating leaves, no extra collage decorations, no text, no watermark, and no artificial AI-looking details.
```

</details>

By [@Naiknelofar788](https://x.com/Naiknelofar788) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1085.md) (CC-BY-4.0) · [Original post](https://x.com/Naiknelofar788/status/2132000750179844294) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### High-angle street shot

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/3ff1eae9fb.jpg" alt="High-angle street shot" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create an extremely realistic photograph of a beautiful young Japanese woman standing on a quiet outdoor street, captured from a slightly elevated top-down camera angle.
She has a naturally beautiful Japanese face, soft facial features, expressive dark brown eyes, a gentle smile, and long, voluminous dark brown hair with natural loose waves falling over her shoulders.
Outfit: She is wearing a navy blue oversized winter hoodie jacket with a thick cream-colored fluffy fleece lining around the hood, a simple white inner top, dark blue wide-leg jeans, and shiny black leather loafers.
Pose: She is looking up directly at the camera with a sweet natural smile. One hand is casually tucked inside her jacket pocket, while the other hand is holding a beautiful bouquet of fresh red roses mixed with tiny white baby's breath flowers and green leaves. The bouquet is wrapped in elegant white cream-colored paper.
Background: A real grey asphalt street with subtle natural texture, a few tiny fallen leaves, and soft afternoon sunlight.
Photography: Candid Japanese street-style photography, shot from above by another person using a professional DSLR camera, natural perspective, realistic facial details, authentic skin texture with visible pores, naturally flowing hair, accurate hands and fingers, realistic clothing folds, soft natural shadows, beautiful warm daylight.
Composition: Vertical 9:16 full-body portrait, subject centered, shoes visible, bouquet clearly visible, natural relaxed posture.
The photograph must look like a genuine spontaneous photo taken on a real Japanese street, not an AI-generated image. Ultra photorealistic, natural colors, high detail, professional photography, 4K quality.
```

</details>

By [@Aqsahere_](https://x.com/Aqsahere_) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1088.md) (CC-BY-4.0) · [Original post](https://x.com/Aqsahere_/status/2132110485223031022) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Photo and drawing

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/2982cbce7f.jpg" alt="Photo and drawing" width="420">

`multi-ref`

<details>
<summary><b>📋 Prompt</b></summary>

```text
Transform the uploaded photograph into a beautiful two-panel photo-to-illustration artwork in a vertical 4:5 composition.

TOP PANEL – ORIGINAL PHOTO: Display the original photograph naturally, preserving its authentic details, subject, environment, lighting, clothing, and composition.

BOTTOM PANEL – CHIBI ILLUSTRATION: Reimagine the exact same subject and moment as an adorable hand-drawn chibi character. Preserve recognizable facial features, hairstyle, clothing, accessories, colors, poses, and important objects from the original photograph. Use charming watercolor and colored-pencil textures, delicate black sketch outlines, soft pastel colors, subtle paper grain, and a handmade scrapbook aesthetic.

CREATIVE DETAILS: Add small playful doodles, stars, hearts, movement lines, and cute illustrations inspired by the original activity. Include a beautiful handwritten title such as a short phrase describing the moment, decorated with colorful watercolor brush strokes.

IMPORTANT: The illustration must clearly represent the exact original photograph, not a random character or scene. Maintain strong visual resemblance and consistent details. Warm, whimsical, expressive, artistic, and irresistibly cute. No watermarks, no social media interface, no unnecessary borders.
```

</details>

By [@Goodmanprotocol](https://x.com/Goodmanprotocol) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1083.md) (CC-BY-4.0) · [Original post](https://x.com/Goodmanprotocol/status/2132057953473871894) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Fantasy fashion

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/1815e7ff2e.jpg" alt="Fantasy fashion" width="420">

`layers`

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create an extraordinarily photorealistic cinematic fantasy fashion portrait of a beautiful adult woman in her mid-twenties, embodying an enchanting woodland fairy inside a luxurious candlelit botanical courtyard. The atmosphere evokes ethereal femininity, magical elegance, romantic mysticism, and the timeless sophistication of fairytale-inspired couture editorials. The image must resemble an authentic luxury fashion photograph, never CGI or digital artwork.

Woman and Facial Features: A graceful woman with luminous warm ivory-olive skin, delicately sculpted cheekbones, an elegant oval face, a refined nose, naturally full rose-pink lips, and expressive almond-shaped hazel-green eyes. Her makeup features softly defined brows, shimmering champagne eyeshadow, delicate eyeliner, peach blush, and glossy rosy lipstick. Her expression is serene and enchantingly mysterious as she looks over her shoulder toward the camera.

Hair: Her extraordinarily long, thick chocolate-brown hair cascades toward her waist in magnificent natural waves. A romantic half-up hairstyle features miniature ivory blossoms, delicate green leaves, and softly tousled face-framing strands.

Outfit and Accessories: She wears an exquisite moss-green fairy-inspired mini dress featuring delicate spaghetti straps, a fitted embroidered bodice, intricate botanical lace, and layered asymmetrical leaf-shaped skirt panels. Magnificent translucent emerald-green butterfly wings extend gracefully from her back, featuring intricate organic vein patterns, iridescent surfaces, and delicate golden reflections. Fine gold botanical armlets with miniature dangling crystals complete her enchanting appearance.

Pose and Composition: Capture her from a rear three-quarter angle, her torso turned sideways while her face looks gracefully back toward the camera. Her arms rest naturally beside her body, allowing the elaborate wings to remain prominently visible.

Environment and Photography: An enchanting courtyard featuring ivy-covered limestone columns, cascading white blossoms, tall black-framed glass doors, glowing candles, and antique lanterns. Warm amber illumination, rich emerald shadows, realistic skin pores, intricate fabric textures, delicate film grain, and dreamy cinematic depth. Shot with an 85mm portrait lens at f/1.8. Luxury woodland fairy couture aesthetic, vertical 9:16 composition. No text, logos, watermarks, artificial skin smoothing, or exaggerated anatomy.
```

</details>

By [@punkhuri1](https://x.com/punkhuri1) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1086.md) (CC-BY-4.0) · [Original post](https://x.com/punkhuri1/status/2132016259772661874) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Toy material test

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/949dfc5e7d.jpg" alt="Toy material test" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
Make an image of a blue axolotl squishy wearing a tuxedo and dancing on stage
```

</details>

By [@doodlestein](https://x.com/doodlestein) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1082.md) (CC-BY-4.0) · [Original post](https://x.com/doodlestein/status/2131894050793853298) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Cyberpunk sprite walk cycle

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/475fc20999.gif" alt="Cyberpunk sprite walk cycle" width="420">

`hex-lock` `layers`

<details>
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

### Flash and a flying cat

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/7843bbaf1d.jpg" alt="Flash and a flying cat" width="420">

`layers` `transparent`

<details>
<summary><b>📋 Prompt</b></summary>

```text
A candid direct-flash snapshot taken at very close range with an ultra-wide lens, looking slightly upward toward the ceiling of a small room.

WOMAN: A woman in her twenties with a small oval face, almond-shaped light brown eyes with soft double eyelids, straight thin brows, a slim straight nose, full lips with a natural rosy tint. Short, layered, chin-length bob in soft dark brown, flung hard toward the left side of the frame, strands separated and frozen mid-motion by the flash, a few flyaway strands standing up from the crown. She leans in close to the camera from the bottom edge of the frame, head tilted slightly forward, chin lowered, eyes looking straight into the lens. A deadpan, slightly sultry blank expression, lips closed and relaxed in a soft pout, heavy-lidded eyes. Small sparkling stud earrings. A fitted black sleeveless turtleneck top in a fine knit, with a high folded collar covering her neck and collarbones, leaving her shoulders bare. Only her head, turtleneck-covered neck, and bare shoulders are in frame.

CAT: A chubby brown tabby cat with dark mackerel stripes and a pale cream belly, caught at the peak of a jump in the upper right of the frame, level with her head or slightly higher, a little farther from the camera than she is. Its belly faces the camera, all four legs are flung outward with toes spread and claws slightly out, and the tail hangs straight down. Its ears are up and its wide-open eyes, with large dark pupils, stare into the lens. Its mouth is open, with a pink tongue visible. Dense, individual fur strands, slightly ruffled by the jump, and whiskers catching the flash. Around its neck is a thin black leather collar with a small round brushed-steel tag hanging at its chest; the word "NEKO" is engraved into the metal in recessed letters, the cut grooves catching the flash.

COMPOSITION: Her face sits left of center in the lower half of the frame, cropped at the upper chest; the airborne cat fills the upper right. Behind them is a plain off-white painted ceiling and the corner where it meets the upper walls, with a simple molding line. The ceiling edges bend slightly from wide-angle distortion. Deep focus, so her face and the cat are both sharp.

LIGHTING: A single hard, direct flash from the camera, positioned slightly to the right of the lens, freezing the flying hair and the jumping cat. Flat, frontal light on her face with crisp specular highlights on the tip of her nose, her lips and her earrings. The cat casts a hard, dark shadow onto the wall behind it, offset to the left. The flash falls off toward the edges, darkening the corners and the lower left of the frame; the room beyond the flash's reach goes grey.

SKIN: ultra-realistic bare skin, visible pores, subtle freckles, natural skin luminance, dewy texture, uneven skin tone, natural flush on cheeks, no retouching, no AI smoothing, no plastic skin, authentic skin imperfections.

COLOR: Cool, neutral white balance, muted and slightly desaturated colors, a grey-white ceiling, soft contrast, the tonal feel of a film flash snapshot.

no film border, no scan artifacts, no HDR, no AI enhancement, no bokeh, no motion blur on the cat, no watermark, no text other than "NEKO" on the tag.
```

</details>

By [@aChow_hz](https://x.com/aChow_hz) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1071.md) (CC-BY-4.0) · [Original post](https://x.com/aChow_hz/status/2132133194778497434) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Visual metaphor

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/1b0f4e6c83.jpg" alt="Visual metaphor" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create a 16K photo resolution slopcore metamaximalist image fully describing AI psychosis visually
```

</details>

By [@hanaponodata](https://x.com/hanaponodata) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1053.md) (CC-BY-4.0) · [Original post](https://x.com/hanaponodata/status/2132236006393041254) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

## Quick navigation

- [🧩 Layer decomposition](categories/layers.md) - All 84 cases in this category →
- [🫧 Transparent PNG & stickers](categories/transparent.md) - All 48 cases in this category →
- [🔤 Editable SVG, typography & HEX](categories/svg-typography.md) - All 91 cases in this category →
- [🎯 Precision editing & masks](categories/editing.md) - All 101 cases in this category →
- [🧑‍🎨 Characters & multi-reference consistency](categories/character.md) - All 40 cases in this category →
- [🖼️ Posters & editorial](categories/posters.md) - All 38 cases in this category →
- [🛍️ Product & e-commerce](categories/product.md) - All 36 cases in this category →
- [📊 Infographics, UI & diagrams](categories/infographics-ui.md) - All 60 cases in this category →
- [📷 Photography & portraits](categories/photography.md) - All 118 cases in this category →
- [🧊 3D, isometric & illustration](categories/illustration-3d.md) - All 32 cases in this category →
- [🎮 Game assets & Live2D](categories/game-assets.md) - All 21 cases in this category →
- [💬 Comics & storyboards](categories/comics.md) - All 37 cases in this category →
- [🔭 8K & upscaling](categories/upscale-8k.md) - All 8 cases in this category →
- [✨ More cases](categories/other.md) - All 42 cases in this category →

## Sources & credits

| Repository | License | Mode | Cases |
|---|---|---|---|
| [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts) | MIT | full | 10 / 0 |
| [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts) | MIT | full | 24 / 0 |
| [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts) | MIT | full | 75 / 0 |
| [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts) | CC-BY-4.0 | full | 113 / 0 |
| [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library) | CC-BY-4.0 | full | 145 / 0 |
| [RaphaelAI-OpenLab/awesome-nano-banana-3-prompts](https://github.com/RaphaelAI-OpenLab/awesome-nano-banana-3-prompts) | MIT (own templates only) | full + link-only | 8 / 35 |
| [plykitai/awesome-nano-banana-3-prompts](https://github.com/plykitai/awesome-nano-banana-3-prompts) | MIT (own blueprints only) | full + link-only | 10 / 4 |
| [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts) | none (repo) / CC-BY-4.0 + Apache-2.0 (Google docs) | full + link-only | 63 / 8 |
| [ailingqu/awesome-nano-banana-3-prompts](https://github.com/ailingqu/awesome-nano-banana-3-prompts) | MIT (code only) | link-only | 0 / 43 |
| [GPTProto/awesome-nano-banana-3-prompts](https://github.com/GPTProto/awesome-nano-banana-3-prompts) | MIT (curation only) | link-only | 0 / 33 |
| [BeatAPI/awesome-nano-banana-3-prompts](https://github.com/BeatAPI/awesome-nano-banana-3-prompts) | MIT tooling + CC BY 4.0 captions; third-party prompts retain rights | link-only | 0 / 133 |
| [freebeatfit/awesome-nano-banana-3-prompts](https://github.com/freebeatfit/awesome-nano-banana-3-prompts) | MIT (code only) | link-only | 0 |
| [evalcases/awesome-nano-banana-3-cases](https://github.com/evalcases/awesome-nano-banana-3-cases) | none | link-only | 0 / 43 |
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
