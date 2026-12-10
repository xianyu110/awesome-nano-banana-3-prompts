# Awesome Nano Banana 3 Prompts

**English** · [简体中文](README_zh.md)

[![Cases](https://img.shields.io/badge/cases-595-FACC15)](data/prompts.json) [![Sync](https://github.com/xianyu110/awesome-nano-banana-3-prompts/actions/workflows/sync.yml/badge.svg)](https://github.com/xianyu110/awesome-nano-banana-3-prompts/actions/workflows/sync.yml) [![Model](https://img.shields.io/badge/model-gemini--nano--banana--3-4285F4)](https://norcanvas.com) [![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

A curated, auto-updated collection of the best **Nano Banana 3** (Google `gemini-nano-banana-3`, released 2026-12-08) prompts and cases, merged from every public NB3 prompt library on GitHub - deduplicated, categorized and credited. A GitHub Action pulls new cases from each source every day.

> 🍌 **Try any prompt on [Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)** - an infinite canvas for AI images with Nano Banana 3 (1K-8K, layers, transparent PNG) built in. Browse 3,700+ more prompts in the [Nor Canvas prompt library](https://norcanvas.com/prompts?utm_source=github&utm_medium=awesome-nano-banana-3-prompts).

_595 cases · 364 with full prompts · 16 sources · updated 2026-12-10_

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
| [🧩 Layer decomposition](categories/layers.md) | 72 |
| [🫧 Transparent PNG & stickers](categories/transparent.md) | 46 |
| [🔤 Editable SVG, typography & HEX](categories/svg-typography.md) | 65 |
| [🎯 Precision editing & masks](categories/editing.md) | 95 |
| [🧑‍🎨 Characters & multi-reference consistency](categories/character.md) | 29 |
| [🖼️ Posters & editorial](categories/posters.md) | 30 |
| [🛍️ Product & e-commerce](categories/product.md) | 31 |
| [📊 Infographics, UI & diagrams](categories/infographics-ui.md) | 40 |
| [📷 Photography & portraits](categories/photography.md) | 81 |
| [🧊 3D, isometric & illustration](categories/illustration-3d.md) | 25 |
| [🎮 Game assets & Live2D](categories/game-assets.md) | 12 |
| [💬 Comics & storyboards](categories/comics.md) | 34 |
| [🔭 8K & upscaling](categories/upscale-8k.md) | 8 |
| [✨ More cases](categories/other.md) | 27 |

## Featured cases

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

### Product Background & Lighting Swap (Label Locked)

<img src="images/d4b87d1d83.webp" alt="Product Background & Lighting Swap (Label Locked)" width="420">

`depth-relight` `hex-lock` `text-render` · 4:5 · 4K

> Moves a raw studio product shot onto a sunlit poolside stone table while keeping every millimeter of the original packaging label intact.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Keep the uploaded sunscreen bottle product 100% intact — preserve its exact silhouette, cap geometry, brand logo, and every line of printed label typography with zero distortion. Replace the plain white studio background with a sunlit Mediterranean limestone poolside table, soft azure water bokeh (#0284C7) in the distance, and dappled palm frond shadows. Add physically accurate warm golden-hour rim light and subtle contact shadow beneath the bottle base.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/precision-editing.json#edit-product-relight-keep-label) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 4-Layer Sneaker Launch Hero Poster

<img src="images/ec6c39ef87.webp" alt="4-Layer Sneaker Launch Hero Poster" width="420">

`hex-lock` `layers` `text-render` · 4:5 · 2K

> Decomposes a dynamic sneaker drop visual into clean background, floating shoe, motion graphics, and headline layers for instant Figma/PSD handoff.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create a commercial sneaker launch poster structured for 4-layer decomposition (background, hero product, graphic accents, typography). Background layer: minimalist brutalist concrete studio backdrop with soft diagonal sunlight gradient (#F4F1EA to #E2DDD3). Foreground subject layer: a futuristic matte-chalk and cobalt-blue running sneaker floating at a 25-degree tilt with crisp natural contact shadow separated cleanly. Graphic accent layer: thin technical gridlines and a subtle speed-arc ring in #1D4ED8. Typography layer: bold condensed uppercase headline 'AERO PULSE 03' at top-left in #111111 and small spec metadata '218G / CARBON PLATE' at bottom-right. Keep clear spatial separation between subject and text for clean background infilling.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/layer-decomposition.json#layered-sneaker-launch-poster) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Die-Cut Vinyl Mascot Sticker (True Alpha)

<img src="images/f2b53f3245.webp" alt="Die-Cut Vinyl Mascot Sticker (True Alpha)" width="420">

`hex-lock` `svg` `transparent` · 1:1 · 2K

> Creates a playful developer mascot sticker with a clean white die-cut border on a native transparent PNG ready for Telegram, Slack, or print.

<details>
<summary><b>📋 Prompt</b></summary>

```text
A charming chibi cyberpunk Shiba Inu developer wearing tiny round glasses and holding a glowing yellow banana-shaped laptop, vibrant cel-shaded vector illustration style with bold clean ink outlines, surrounded by a uniform thick matte white die-cut sticker border (#FFFFFF). Centered composition, isolated on a 100% transparent RGBA background with zero background elements or stray particles.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/transparent-rgba.json#rgba-diecut-mascot-sticker) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Transparent 3D Tactile Glass UI Icon

<img src="images/02894d13b4.webp" alt="Transparent 3D Tactile Glass UI Icon" width="420">

`hex-lock` `transparent` · 1:1 · 2K

> Generates a single crisp frosted-glass and neon-amber 3D app icon on a true RGBA transparent canvas with zero halo fringe.

<details>
<summary><b>📋 Prompt</b></summary>

```text
A single centered 3D tactile frosted-glass camera aperture icon with a glowing warm amber core (#F59E0B) and subtle metallic silver rim (#E2E8F0), isometric 3/4 view, soft studio rim lighting, crisp silhouette, isolated on a pure 100% transparent RGBA alpha background. No backdrop, no floor plane, no cast shadow outside the object silhouette, clean anti-aliased edges ready for UI/UX integration.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/transparent-rgba.json#rgba-3d-clay-ui-icon-set) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Dark-Mode AI Observability SaaS Dashboard UI Mockup

<img src="images/17c607f504.webp" alt="Dark-Mode AI Observability SaaS Dashboard UI Mockup" width="420">

`hex-lock` `text-render` · 16:9

> Generates a crisp 16:9 Linear/Vercel-inspired dark-mode SaaS dashboard UI mockup inside a frameless macOS browser with legible KPI cards, area chart, and model latency table.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Ultra-clean modern dark-mode SaaS web application UI design presentation mockup for an AI observability platform named "PulseTrace", 16:9 widescreen. Displayed inside a sleek frameless macOS browser window floating over a subtle radial obsidian-to-indigo gradient background (#090D16 to #111827). Left slim sidebar with clean icons and crisp labels: "Overview", "Traces", "Models", "Costs", "Alerts", "Settings". Top header displays "LLM Production Overview" and a pill badge "Last 24 Hours". Top row shows four refined dark-glass KPI cards with crisp numerals and emerald/amber trend pills: "Total Requests 1.42M (+12.4%)", "Avg Latency 418ms (-8.1%)", "Token Cost $384.20", "Success Rate 99.94%". Main center panel shows a glowing smooth teal-and-violet area chart titled "Request Volume & P95 Latency" with clean axes. Bottom panel displays a neat structured table titled "Recent Model Runs" with columns Model, Latency, Tokens, Status ("gemini-nano-banana-3", "gemini-4-neon", green "200 OK" badges). Linear and Vercel inspired design system, crisp Inter sans-serif typography, 1px hairline borders, pixel-sharp UI legibility.
```

</details>

By [magiccodelab](https://github.com/magiccodelab) · Source [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts/blob/main/prompts/008-saas-analytics-dashboard-ui-mockup.json) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Brand Merch Kit Flat-Lay (4 Locked Colors)

<img src="images/1a97610b93.webp" alt="Brand Merch Kit Flat-Lay (4 Locked Colors)" width="420">

`hex-lock` `multi-ref` · 4:3 · 4K

> Generates a cohesive brand identity kit (tote bag, enamel pin, notebook, and coffee cup) sharing the exact same 4-color HEX palette.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Overhead editorial flat-lay of a cohesive startup brand merchandise kit arranged on a matte warm stone surface (#E7E5E4). Items include a heavy canvas tote bag, a hardcover notebook, an insulated tumbler, and a woven lanyard. Lock brand colors consistently across every item: primary ink black (#18181B), signature acid yellow (#EAB308), crisp off-white (#FAFAF9), and slate gray (#52525B). Print the geometric wordmark 'BANANA LABS' in Futura Bold on the tote and notebook cover with natural fabric and paper embossing. Soft even overhead daylight, crisp commercial brand-book aesthetic.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/brand-control.json#brand-merch-tote-flatlay) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Luxury Botanical Perfume Bottle Commercial Studio Photography

<img src="images/271fa5b18a.webp" alt="Luxury Botanical Perfume Bottle Commercial Studio Photography" width="420">

`hex-lock` `text-render` · 3:4

> Produces medium-format commercial perfume photography on raw travertine stone with authentic thick-glass caustics, walnut cap texture, and crisp cotton-paper label typography.

<details>
<summary><b>📋 Prompt</b></summary>

```text
High-fashion commercial studio product photography of a luxury botanical perfume bottle, 3:4 vertical. A heavy architectural square thick-walled clear glass flacon filled with warm golden-amber fragrance liquid (#D97706), topped with a brushed matte walnut wood cylindrical cap. Center front of the bottle features a textured ivory cotton-paper label with razor-sharp serif typography reading "SOLSTICE", smaller sans-serif "NO. 04 · CEDAR & BERGAMOT", and bottom line "EAU DE PARFUM 100ML". The bottle rests on a raw honed travertine stone plinth angled subtly toward camera, surrounded by a fresh sliced green bergamot, a small cedar twig, and delicate sunlit glass caustics dancing across warm sand-beige plaster backdrop (#F3ECE1). Shot on Hasselblad medium format 80mm f/4, dramatic late-afternoon golden sunlight from the right with soft fill, authentic glass thickness, liquid meniscus, and natural shadows, zero plastic sheen.
```

</details>

By [magiccodelab](https://github.com/magiccodelab) · Source [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts/blob/main/prompts/006-luxury-botanical-perfume-studio.json) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### High-Speed Sparkling Yuzu Can Splash Shot

<img src="images/56fbf3f70d.webp" alt="High-Speed Sparkling Yuzu Can Splash Shot" width="420">

`hex-lock` `text-render` · 4:5 · 4K

> Captures crisp condensation droplets, suspended citrus slices, and an angled aluminum can with readable front label branding.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Commercial high-speed studio beverage photography of a sleek matte-white 330ml aluminum sparkling yuzu drink can tilted dynamically at 15 degrees. Crisp printed can design featuring bold minimal green lettering 'YUZU SPARK' (#15803D) and a clean yellow citrus circle (#FACC15). Cold condensation droplets beading on the chilled metal surface. Dynamic crystal-clear sparkling water splash, floating translucent ice cubes, and fresh yuzu slices frozen mid-air around the can. Bright sunlit citrus yellow backdrop (#FEF08A), razor-sharp 1/4000s freeze-motion strobe lighting.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/ecommerce-marketing.json#ecom-beverage-splash-hero) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### High-CTR DTC Split-Screen Benefit Ad

<img src="images/6088201553.webp" alt="High-CTR DTC Split-Screen Benefit Ad" width="420">

`hex-lock` `text-render` · 4:5 · 2K

> Creates a clean Meta/Instagram 4:5 performance ad with product hero, concise value callouts, and clear negative space for CTA badges.

<details>
<summary><b>📋 Prompt</b></summary>

```text
High-converting DTC social media performance ad (4:5) for a minimalist ergonomic desk lamp. Clean warm off-white editorial background (#F8F7F4). Center-right: matte black anodized aluminum desk lamp (#18181B) casting a warm 3000K amber glow across a tidy walnut desk corner. Left side clean typography stack: bold sans-serif headline 'ZERO GLARE. PURE FOCUS.' in #111111, three crisp minimal checkmark callouts ('CRI 98+ True Color', 'Touchless Dimming', 'USB-C Power'), and a subtle pill badge at bottom-left reading '30-DAY HOME TRIAL' in #D97706. Balanced commercial hierarchy, zero clutter.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/ecommerce-marketing.json#ecom-dtc-performance-ad-split) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Swiss Modernist Architectural Design Magazine Cover

<img src="images/6a588d605e.webp" alt="Swiss Modernist Architectural Design Magazine Cover" width="420">

`hex-lock` `text-render` · 3:4

> Combines brutalist concrete spiral staircase photography and a vermilion scale figure with a bold condensed Swiss grotesk masthead, grid-aligned cover lines, and crisp barcode.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Award-winning international architectural design magazine cover in Swiss modernist editorial style, 3:4 vertical. Full-bleed dramatic architectural photography of a monumental brutalist raw concrete spiral staircase bathed in sharp geometric afternoon sunlight and deep architectural shadows, with a solitary figure in a long vermilion-red coat ascending mid-frame for scale. Across the top edge, a bold ultra-clean condensed grotesk white masthead reads "MONOLITH" with subtle depth overlap behind the upper concrete arch. Below the masthead on the left in refined Swiss grid alignment: "ISSUE 14 · WINTER 2026". Lower-left structured cover lines in crisp white and warm vermilion (#E11D48) sans-serif: "CONCRETE & LIGHT", "Inside Tokyo's Quiet Megastructures", "Minimalist Studios of Zurich", "Plus: Tactile Material Archive". Lower-right small crisp white barcode block and "USD $18 / EUR €16". Kinfolk meets ArchDaily museum-grade editorial print design, crisp ink legibility, balanced negative space.
```

</details>

By [magiccodelab](https://github.com/magiccodelab) · Source [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts/blob/main/prompts/009-swiss-editorial-magazine-cover.json) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Exact HEX & Font Coffee Tin Packaging

<img src="images/861d76f5b1.webp" alt="Exact HEX & Font Coffee Tin Packaging" width="420">

`hex-lock` `text-render` · 4:5 · 4K

> Locks exact brand HEX colors and named Swiss typography onto a matte aluminum specialty coffee tin in studio lighting.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Studio product photography of a cylindrical matte specialty coffee tin standing on a neutral light gray plinth (#F3F4F6). Strict brand color locking: tin body in exact matte forest green (#14532D), minimalist front label band in warm cream (#FEF9C3), accent stripe in burnt terracotta (#C2410C). Typography rendered cleanly on the label using Helvetica Neue Bold for the brand name 'VERDANT ROAST' in #14532D, and IBM Plex Mono Regular for origin specs 'ETHIOPIA YIRGACHEFFE • WASHED • 250G' in #1F2937. Soft diffused studio box lighting, sharp focus on label ink texture, zero spelling errors.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/brand-control.json#brand-hex-coffee-packaging) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Bilingual CJK & English Kyoto Uji Matcha Exhibition Poster

<img src="images/a99fce17ec.webp" alt="Bilingual CJK & English Kyoto Uji Matcha Exhibition Poster" width="420">

`hex-lock` `text-render` · 3:4

> Balances bold English serif headlines with vertical Song/Mincho CJK typography, a vermilion seal stamp, and Washi paper texture around overhead ceramic tea bowl photography.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Refined contemporary bilingual exhibition poster celebrating Japanese Uji matcha craftsmanship, 3:4 vertical, warm textured Washi handmade paper background (#F5F1E8) with subtle thin olive-green editorial border lines. Center-lower focal photograph: overhead 30-degree studio still life of a handcrafted matte black Raku ceramic chawan tea bowl filled with vibrant velvety jade-green whisked matcha foam, resting beside a natural bamboo chasen whisk and a tiny mound of luminous ceremonial matcha powder on dark slate. Upper editorial typography grid with crisp alignment combining bold dark-forest serif English title "UJI MATCHA" and elegant vertical Chinese/Kanji characters "宇治抹茶 · 秋季初摘" in refined Song/Mincho serif, paired with a small vermilion-red traditional square seal stamp reading "茶道". Bottom clean horizontal footer strip with crisp small typography: "AUTUMN HARVEST 2026  |  KYOTO CRAFT EXHIBITION  |  京都宇治手作茶展". High-craft gallery print aesthetic, razor-sharp English and CJK character strokes, zero artifacts.
```

</details>

By [magiccodelab](https://github.com/magiccodelab) · Source [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts/blob/main/prompts/010-bilingual-kyoto-matcha-poster.json) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Minimalist Chinese Craft Tea Exhibition Poster

<img src="images/ad45d6f31c.webp" alt="Minimalist Chinese Craft Tea Exhibition Poster" width="420">

`hex-lock` `text-render` · 3:4 · 4K

> Showcases Nano Banana 3's accurate Chinese character rendering with vertical editorial typography, seal stamp, and serene ceramic photography.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Modern neo-Chinese minimalist exhibition poster (3:4) celebrating artisanal oolong tea. Warm rice-paper textured background (#F5F0E6). Lower center: macro studio photograph of a handcrafted celadon porcelain teacup emitting a wisp of delicate steam on a dark slate tray. Top-right vertical Chinese serif typography in ink black (#1C1917): '春山寻茶' in large Songti/Mingti typeface, accompanied by smaller vertical subtext '二零二六 · 东方茶器美学展' and a tiny vermilion red square seal stamp (#B91C1C). Bottom-left subtle English caption 'SPRING MOUNTAIN TEA EXHIBITION' in light tracking. Museum-grade editorial grid, crisp accurate Chinese strokes.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/multilingual-posters.json#poster-chinese-tea-editorial) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Bilingual CN/EN AI Developer Summit Poster

<img src="images/bb71e8382f.webp" alt="Bilingual CN/EN AI Developer Summit Poster" width="420">

`hex-lock` `text-render` · 3:4 · 2K

> Combines bold Chinese headline and clean English metadata on a Swiss neo-brutalist grid without glyph distortion.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Contemporary Swiss neo-brutalist tech conference poster (3:4) with crisp Chinese-English bilingual typography. High-contrast off-white canvas (#FAFAFA) structured with thin 1px black grid lines (#111111) and electric cobalt accents (#2563EB). Top header row: '2026 SHANGHAI' left, 'DEC 18–20' right in JetBrains Mono. Center hero typography: bold Chinese Heiti headline '下一代视觉智能' stacked directly above 'NEXT-GEN VISUAL AI SUMMIT' in Helvetica Neue Bold. Lower half: abstract translucent 3D glass prism refracting blue light behind the grid. Bottom bar: '免费报名 · GETNANOBANANA3.COM'. Razor-sharp kerning and zero garbled characters.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/multilingual-posters.json#poster-bilingual-tech-summit) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Multi-Turn Model Outfit Swap (Identity Locked)

<img src="images/c0c27d7bca.webp" alt="Multi-Turn Model Outfit Swap (Identity Locked)" width="420">

`hex-lock` `multi-ref` · 3:4 · 2K

> Changes a fashion model's jacket across iterative edits while preserving exact facial identity, hair strands, pose, and street background.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Edit the uploaded street-style portrait by isolating ONLY the model's outer jacket. Replace the denim jacket with a tailored oversized charcoal wool trench coat (#27272A) with matte horn buttons and natural shoulder drape. Strictly preserve the model's exact face, expression, hairstyle, hands, white t-shirt underneath, trousers, pose, and the blurred Tokyo street background with identical natural overcast lighting.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/precision-editing.json#edit-multi-turn-fashion-lookbook) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Isometric Indie Game Prop — Alchemist Potion

<img src="images/c8ccbcdada.webp" alt="Isometric Indie Game Prop — Alchemist Potion" width="420">

`hex-lock` `transparent` · 1:1 · 2K

> Produces a production-ready translucent RPG inventory item with clean alpha edges around glass and glowing liquid.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Hand-painted stylized 2.5D RPG game inventory item: an ornate crystal alchemist potion flask filled with swirling bioluminescent emerald liquid (#10B981), sealed with a wax-dipped cork stopper and tiny brass rune tag. Crisp readable silhouette, warm top-left key light, subtle internal glow, centered with 10% margin on a pure transparent RGBA background. No ground shadow, game-engine ready sprite asset.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/transparent-rgba.json#rgba-isometric-rpg-prop) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Executive Brand Keynote Title Slide

<img src="images/d0f0f84da4.webp" alt="Executive Brand Keynote Title Slide" width="420">

`hex-lock` `text-render` · 16:9 · 2K

> Creates a crisp 16:9 keynote slide adhering strictly to a corporate palette and specific editorial serif + sans-serif font pairing.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Minimalist executive keynote title slide (16:9) with strict brand guidelines. Background: solid deep midnight navy (#0A192F) with a subtle architectural glass refraction light beam on the right side in electric cyan (#38BDF8). Left-aligned typography grid: headline 'Q4 PRODUCT ROADMAP' in Playfair Display Bold (#F8FAFC), subheadline 'Building Structured Visual Intelligence' in Inter Medium (#94A3B8), and small pill badge 'CONFIDENTIAL • 2026' bordered in #38BDF8 at top-left. Generous Swiss-grid margins, razor-sharp kerning, clean presentation-ready layout.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/brand-control.json#brand-keynote-title-slide) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

## Latest additions

### Convert a map pin into an isometric landmark

<details>
<summary><b>📋 Prompt</b></summary>

```text
この場所を使って、ランドマークをアイソメトリック画像（建物のみ）にし、ゲーム『Theme Park』のスタイルで作成してください。
```

</details>

By [@tetumemo](https://x.com/tetumemo) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/convert-a-map-pin-into-an-isometric-landmark-c063.md) (CC-BY-4.0) · [Original post](https://x.com/tetumemo/status/2130457122223837379) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Infographic card: stay hydrated

`svg` `text-render`

<details>
<summary><b>📋 Prompt</b></summary>

```text
Clean infographic-style card for social media about drinking water. A title at the top reads "STAY HYDRATED". Below it, three evenly spaced rows, each with a simple flat icon on the left and a short label on the right: a water glass with "8 GLASSES A DAY", a sun with "MORE WHEN IT'S HOT", and a lemon slice with "ADD SOME FRUIT". Soft aqua and white palette, rounded sans-serif type, plenty of white space, flat vector style. No other text.
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#hydration-infographic-card) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Golden hour portrait in a sunflower field

<details>
<summary><b>📋 Prompt</b></summary>

```text
Outdoor portrait of a man in his thirties with vitiligo patches on his face and hands, laughing naturally as he stands among tall sunflowers at golden hour. He wears a faded olive work shirt and a straw hat pushed back. Low warm backlight creates a glowing rim around him, the sunflowers fade into soft bokeh behind. 85mm lens, natural skin texture, true-to-life color, an honest joyful mood.
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#sunflower-field-golden-hour-portrait) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Sprite sheet: 3x3 jumping animation grid

<details>
<summary><b>📋 Prompt</b></summary>

```text
Sprite sheet of a jumping illustration, 3x3 grid, white background, sequence,
frame-by-frame animation, square aspect ratio.
```

</details>

By [Google (Google Gemini cookbook — Get Started with Nano Banana)](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) · Source [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts#g-81) (Apache-2.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Six-Panel 3:00 AM Artisan Bakery Cinematic Storyboard Sheet

`multi-ref` `text-render` · 16:9 · 4K

> Direct a 6-beat short film on one annotated contact sheet—locking the baker's likeness, cool moonlight-vs-warm-oven color script, and camera progression from wide to close-up.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create a clean 3x2 cinematic six-panel storyboard sheet on warm off-white paper with numbered shot captions and brief camera-composition notes beneath each 16:9 frame, telling the quiet morning story of a female artisan baker starting work at 3:00 AM. Panel 1: "EMPTY BAKERY KITCHEN — 3:00 AM" (static wide shot, cool blue moonlight through tall windows). Panel 2: "SHAPING DOUGH" (side medium shot, warm overhead lamp on hands and flour). Panel 3: "SLIDING TRAYS INTO THE OVEN" (over-shoulder medium shot, golden oven glow). Panel 4: "WAITING BY THE WINDOW" (calm profile holding a mug looking at rainy streetlamps). Panel 5: "FIRST CUSTOMER AT THE DOOR" (over-shoulder backlit silhouette at glass entry). Panel 6: "WARM BREAD & SHUTTERS RISE" (low close-up on steaming sourdough loaves beside a chalkboard reading "Fresh Bread 3AM"). Maintain strict character, apron, kitchen layout, and blue-amber color continuity across all six panels.
```

</details>

By [YouArt Open Source](https://github.com/youart-open-source/awesome-gpt-image-2-5-prompts) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#six-panel-3am-bakery-cinematic-storyboard) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Edit: one product in four colorways

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create a 2 by 2 grid showing this exact sneaker in four colorways: all white, sage green, navy blue and sand beige. Same shoe shape, materials, angle, lighting and light grey background in every cell. No text, no logos.
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#edit-product-colorways-grid) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Edit: swap the model, keep the outfit

<details>
<summary><b>📋 Prompt</b></summary>

```text
Replace the woman with a man in his thirties with short curly brown hair and a neatly trimmed beard. Keep the exact same camel wool coat, cream turtleneck, blue jeans, white sneakers, pose, framing, studio backdrop and lighting unchanged.
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#edit-swap-model-keep-outfit) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Tokyo Specialty Coffee Zine Cover (JP/EN)

<img src="images/fa975e2a79.webp" alt="Tokyo Specialty Coffee Zine Cover (JP/EN)" width="420">

`hex-lock` `text-render` · 3:4 · 2K

> Pairs clean Japanese Katakana/Kanji titles with editorial photography for authentic indie print magazine aesthetics.

<details>
<summary><b>📋 Prompt</b></summary>

```text
Independent Japanese lifestyle magazine cover (3:4) titled '珈琲時間' in refined bold Mincho typeface (#1E1B18) centered across the top in crisp white margin, paired with English sub-masthead 'TOKYO COFFEE JOURNAL • ISSUE 14' in subtle tracked sans-serif. Main cover photo: candid warm morning sunlight hitting a glass pour-over carafe and ceramic mug on a weathered cedar counter inside a quiet Shibuya kissaten. Bottom-left Japanese feature callout in clean Gothic font: '浅煎りの美学 / 渋谷・代官山 12選'. Authentic matte paper print look, accurate Japanese characters.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/multilingual-posters.json#poster-japanese-coffee-zine) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### WPA Vintage National Park Screenprint Landscape Poster

`8k` `svg` `text-render` `upscale` · 16:9 · 8K

> Capture heroic mountain silhouettes, hazy atmospheric layers, authentic screen-print ink grain, and bold vintage poster typography in burnt orange, sage, and navy.

<details>
<summary><b>📋 Prompt</b></summary>

```text
WPA National Park poster style, flat vector illustration, majestic mountain landscape, limited color palette of burnt orange, sage green, and navy blue, screen print texture, bold vintage typography, hazy atmospheric perspective, heroic and timeless
```

</details>

By [2slides Community](https://github.com/2slides/awesome-nano-banana-ppt-prompts) · Source [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#wpa-national-park-vintage-screenprint-poster) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Edit: product held in hand

<details>
<summary><b>📋 Prompt</b></summary>

```text
Show this exact serum bottle held in a woman's hand above a white bathroom sink, soft morning light from a window, folded towels and a small plant softly blurred in the background, lifestyle product photo. Keep the bottle, label and dropper exactly as they are.
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#edit-product-in-hand) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

## Quick navigation

- [🧩 Layer decomposition](categories/layers.md) - All 72 cases in this category →
- [🫧 Transparent PNG & stickers](categories/transparent.md) - All 46 cases in this category →
- [🔤 Editable SVG, typography & HEX](categories/svg-typography.md) - All 65 cases in this category →
- [🎯 Precision editing & masks](categories/editing.md) - All 95 cases in this category →
- [🧑‍🎨 Characters & multi-reference consistency](categories/character.md) - All 29 cases in this category →
- [🖼️ Posters & editorial](categories/posters.md) - All 30 cases in this category →
- [🛍️ Product & e-commerce](categories/product.md) - All 31 cases in this category →
- [📊 Infographics, UI & diagrams](categories/infographics-ui.md) - All 40 cases in this category →
- [📷 Photography & portraits](categories/photography.md) - All 81 cases in this category →
- [🧊 3D, isometric & illustration](categories/illustration-3d.md) - All 25 cases in this category →
- [🎮 Game assets & Live2D](categories/game-assets.md) - All 12 cases in this category →
- [💬 Comics & storyboards](categories/comics.md) - All 34 cases in this category →
- [🔭 8K & upscaling](categories/upscale-8k.md) - All 8 cases in this category →
- [✨ More cases](categories/other.md) - All 27 cases in this category →

## Sources & credits

| Repository | License | Mode | Cases |
|---|---|---|---|
| [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts) | MIT | full | 10 / 0 |
| [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts) | MIT | full | 24 / 0 |
| [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts) | MIT | full | 75 / 0 |
| [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts) | CC-BY-4.0 | full | 113 / 0 |
| [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library) | CC-BY-4.0 | full | 61 / 0 |
| [RaphaelAI-OpenLab/awesome-nano-banana-3-prompts](https://github.com/RaphaelAI-OpenLab/awesome-nano-banana-3-prompts) | MIT (own templates only) | full + link-only | 8 / 2 |
| [plykitai/awesome-nano-banana-3-prompts](https://github.com/plykitai/awesome-nano-banana-3-prompts) | MIT (own blueprints only) | full + link-only | 10 / 4 |
| [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts) | none (repo) / CC-BY-4.0 + Apache-2.0 (Google docs) | full + link-only | 63 / 8 |
| [ailingqu/awesome-nano-banana-3-prompts](https://github.com/ailingqu/awesome-nano-banana-3-prompts) | MIT (code only) | link-only | 0 / 24 |
| [GPTProto/awesome-nano-banana-3-prompts](https://github.com/GPTProto/awesome-nano-banana-3-prompts) | MIT (curation only) | link-only | 0 / 33 |
| [BeatAPI/awesome-nano-banana-3-prompts](https://github.com/BeatAPI/awesome-nano-banana-3-prompts) | MIT tooling + CC BY 4.0 captions; third-party prompts retain rights | link-only | 0 / 133 |
| [freebeatfit/awesome-nano-banana-3-prompts](https://github.com/freebeatfit/awesome-nano-banana-3-prompts) | MIT (code only) | link-only | 0 |
| [evalcases/awesome-nano-banana-3-cases](https://github.com/evalcases/awesome-nano-banana-3-cases) | none | link-only | 0 / 18 |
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
