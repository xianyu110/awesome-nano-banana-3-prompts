# Awesome Nano Banana 3 提示词大全

[English](README.md) · **简体中文**

[![Cases](https://img.shields.io/badge/cases-595-FACC15)](data/prompts.json) [![Sync](https://github.com/xianyu110/awesome-nano-banana-3-prompts/actions/workflows/sync.yml/badge.svg)](https://github.com/xianyu110/awesome-nano-banana-3-prompts/actions/workflows/sync.yml) [![Model](https://img.shields.io/badge/model-gemini--nano--banana--3-4285F4)](https://norcanvas.com) [![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

收录 **Nano Banana 3**（Google `gemini-nano-banana-3`，2026-12-08 发布）最好用的提示词和案例。把 GitHub 上各家公开的 NB3 提示词库合在一起，去重、分类、标明出处，集各家之所长。GitHub Action 每天自动拉取各家的新案例。

> 🍌 **任何一条提示词都可以直接在 [Nor Canvas](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts) 里试** - 内置 Nano Banana 3 的 AI 无限画布，支持 1K-8K、图层拆分、透明 PNG。更多 3700+ 条提示词见 [Nor Canvas 提示词库](https://norcanvas.com/zh/prompts?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)。

_共 595 个案例 · 364 个含完整提示词 · 16 个来源 · 更新于 2026-12-10_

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
| [🧩 图层拆分](categories/layers.zh.md) | 72 |
| [🫧 透明 PNG 与贴纸](categories/transparent.zh.md) | 46 |
| [🔤 可编辑 SVG、字体与 HEX 配色](categories/svg-typography.zh.md) | 65 |
| [🎯 精准编辑与蒙版](categories/editing.zh.md) | 95 |
| [🧑‍🎨 角色与多图一致性](categories/character.zh.md) | 29 |
| [🖼️ 海报与版式](categories/posters.zh.md) | 30 |
| [🛍️ 产品与电商](categories/product.zh.md) | 31 |
| [📊 信息图、UI 与图解](categories/infographics-ui.zh.md) | 40 |
| [📷 摄影与人像](categories/photography.zh.md) | 81 |
| [🧊 3D、等距与插画](categories/illustration-3d.zh.md) | 25 |
| [🎮 游戏素材与 Live2D](categories/game-assets.zh.md) | 12 |
| [💬 漫画与分镜](categories/comics.zh.md) | 34 |
| [🔭 8K 与超分](categories/upscale-8k.zh.md) | 8 |
| [✨ 更多案例](categories/other.zh.md) | 27 |

## 精选案例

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

### 4 层可拆解球鞋首发商业海报

<img src="images/ec6c39ef87.webp" alt="4 层可拆解球鞋首发商业海报" width="420">

`HEX 锁色` `图层` `文字渲染` · 4:5 · 2K

> 将球鞋首发主视觉自动拆分为背景、悬浮球鞋、动感图形与标题文字 4 个独立图层，背景自动补全，方便直接进 PSD/Figma 调整构图。

<details>
<summary><b>📋 提示词</b></summary>

```text
Create a commercial sneaker launch poster structured for 4-layer decomposition (background, hero product, graphic accents, typography). Background layer: minimalist brutalist concrete studio backdrop with soft diagonal sunlight gradient (#F4F1EA to #E2DDD3). Foreground subject layer: a futuristic matte-chalk and cobalt-blue running sneaker floating at a 25-degree tilt with crisp natural contact shadow separated cleanly. Graphic accent layer: thin technical gridlines and a subtle speed-arc ring in #1D4ED8. Typography layer: bold condensed uppercase headline 'AERO PULSE 03' at top-left in #111111 and small spec metadata '218G / CARBON PLATE' at bottom-right. Keep clear spatial separation between subject and text for clean background infilling.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/layer-decomposition.json#layered-sneaker-launch-poster) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 模切贴纸风 IP 吉祥物（真透明底）

<img src="images/f2b53f3245.webp" alt="模切贴纸风 IP 吉祥物（真透明底）" width="420">

`HEX 锁色` `SVG` `透明` · 1:1 · 2K

> 生成带完整白色模切描边的潮酷吉祥物贴纸，原生透明背景无需抠图，可直接用于 Slack/Telegram 表情包或实体贴纸印刷。

<details>
<summary><b>📋 提示词</b></summary>

```text
A charming chibi cyberpunk Shiba Inu developer wearing tiny round glasses and holding a glowing yellow banana-shaped laptop, vibrant cel-shaded vector illustration style with bold clean ink outlines, surrounded by a uniform thick matte white die-cut sticker border (#FFFFFF). Centered composition, isolated on a 100% transparent RGBA background with zero background elements or stray particles.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/transparent-rgba.json#rgba-diecut-mascot-sticker) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 原生透明底 3D 磨砂玻璃 UI 图标

<img src="images/02894d13b4.webp" alt="原生透明底 3D 磨砂玻璃 UI 图标" width="420">

`HEX 锁色` `透明` · 1:1 · 2K

> 直接生成真 4 通道透明底 3D 磨砂玻璃质感 UI 图标，边缘干净无白边杂色，直接拖进网页或 App 设计稿。

<details>
<summary><b>📋 提示词</b></summary>

```text
A single centered 3D tactile frosted-glass camera aperture icon with a glowing warm amber core (#F59E0B) and subtle metallic silver rim (#E2E8F0), isometric 3/4 view, soft studio rim lighting, crisp silhouette, isolated on a pure 100% transparent RGBA alpha background. No backdrop, no floor plane, no cast shadow outside the object silhouette, clean anti-aliased edges ready for UI/UX integration.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/transparent-rgba.json#rgba-3d-clay-ui-icon-set) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Linear 级暗黑模式 AI 可观测性 SaaS 数据看板 UI 样机

<img src="images/17c607f504.webp" alt="Linear 级暗黑模式 AI 可观测性 SaaS 数据看板 UI 样机" width="420">

`HEX 锁色` `文字渲染` · 16:9

> 16:9 无边框 macOS 浏览器暗色 SaaS 控制台 UI 演示样机，包含左侧导航、4 张玻璃 KPI 卡片、双线面积图与模型耗时明细表，界面文字清晰可用。

<details>
<summary><b>📋 提示词</b></summary>

```text
Ultra-clean modern dark-mode SaaS web application UI design presentation mockup for an AI observability platform named "PulseTrace", 16:9 widescreen. Displayed inside a sleek frameless macOS browser window floating over a subtle radial obsidian-to-indigo gradient background (#090D16 to #111827). Left slim sidebar with clean icons and crisp labels: "Overview", "Traces", "Models", "Costs", "Alerts", "Settings". Top header displays "LLM Production Overview" and a pill badge "Last 24 Hours". Top row shows four refined dark-glass KPI cards with crisp numerals and emerald/amber trend pills: "Total Requests 1.42M (+12.4%)", "Avg Latency 418ms (-8.1%)", "Token Cost $384.20", "Success Rate 99.94%". Main center panel shows a glowing smooth teal-and-violet area chart titled "Request Volume & P95 Latency" with clean axes. Bottom panel displays a neat structured table titled "Recent Model Runs" with columns Model, Latency, Tokens, Status ("gemini-nano-banana-3", "gemini-4-neon", green "200 OK" badges). Linear and Vercel inspired design system, crisp Inter sans-serif typography, 1px hairline borders, pixel-sharp UI legibility.
```

</details>

作者 [magiccodelab](https://github.com/magiccodelab) · 来源 [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts/blob/main/prompts/008-saas-analytics-dashboard-ui-mockup.json) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 四色精准锁控品牌周边平拍套装

<img src="images/1a97610b93.webp" alt="四色精准锁控品牌周边平拍套装" width="420">

`HEX 锁色` `多图参考` · 4:3 · 4K

> 生成帆布袋、徽章、笔记本与咖啡杯组成的完整品牌周边平拍图，4 个品牌色号在所有物料上高度统一。

<details>
<summary><b>📋 提示词</b></summary>

```text
Overhead editorial flat-lay of a cohesive startup brand merchandise kit arranged on a matte warm stone surface (#E7E5E4). Items include a heavy canvas tote bag, a hardcover notebook, an insulated tumbler, and a woven lanyard. Lock brand colors consistently across every item: primary ink black (#18181B), signature acid yellow (#EAB308), crisp off-white (#FAFAF9), and slate gray (#52525B). Print the geometric wordmark 'BANANA LABS' in Futura Bold on the tote and notebook cover with natural fabric and paper embossing. Soft even overhead daylight, crisp commercial brand-book aesthetic.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/brand-control.json#brand-merch-tote-flatlay) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 高奢植物调香水商业棚拍静物摄影（焦散光影）

<img src="images/271fa5b18a.webp" alt="高奢植物调香水商业棚拍静物摄影（焦散光影）" width="420">

`HEX 锁色` `文字渲染` · 3:4

> 哈苏中画幅商业棚拍高奢植物调香水大片：厚底玻璃焦散光影、胡桃木瓶盖与天然洞石底座相互映衬，棉纸标签文字锐利无畸变。

<details>
<summary><b>📋 提示词</b></summary>

```text
High-fashion commercial studio product photography of a luxury botanical perfume bottle, 3:4 vertical. A heavy architectural square thick-walled clear glass flacon filled with warm golden-amber fragrance liquid (#D97706), topped with a brushed matte walnut wood cylindrical cap. Center front of the bottle features a textured ivory cotton-paper label with razor-sharp serif typography reading "SOLSTICE", smaller sans-serif "NO. 04 · CEDAR & BERGAMOT", and bottom line "EAU DE PARFUM 100ML". The bottle rests on a raw honed travertine stone plinth angled subtly toward camera, surrounded by a fresh sliced green bergamot, a small cedar twig, and delicate sunlit glass caustics dancing across warm sand-beige plaster backdrop (#F3ECE1). Shot on Hasselblad medium format 80mm f/4, dramatic late-afternoon golden sunlight from the right with soft fill, authentic glass thickness, liquid meniscus, and natural shadows, zero plastic sheen.
```

</details>

作者 [magiccodelab](https://github.com/magiccodelab) · 来源 [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts/blob/main/prompts/006-luxury-botanical-perfume-studio.json) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 高速快门柚子气泡水飞溅商业主图

<img src="images/56fbf3f70d.webp" alt="高速快门柚子气泡水飞溅商业主图" width="420">

`HEX 锁色` `文字渲染` · 4:5 · 4K

> 高速凝固水花、冰块与鲜柚切片，铝罐表面冷凝水珠细腻逼真，罐身品牌字样完整清晰。

<details>
<summary><b>📋 提示词</b></summary>

```text
Commercial high-speed studio beverage photography of a sleek matte-white 330ml aluminum sparkling yuzu drink can tilted dynamically at 15 degrees. Crisp printed can design featuring bold minimal green lettering 'YUZU SPARK' (#15803D) and a clean yellow citrus circle (#FACC15). Cold condensation droplets beading on the chilled metal surface. Dynamic crystal-clear sparkling water splash, floating translucent ice cubes, and fresh yuzu slices frozen mid-air around the can. Bright sunlit citrus yellow backdrop (#FEF08A), razor-sharp 1/4000s freeze-motion strobe lighting.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/ecommerce-marketing.json#ecom-beverage-splash-hero) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 高点击率 DTC 品牌信息流对比广告图

<img src="images/6088201553.webp" alt="高点击率 DTC 品牌信息流对比广告图" width="420">

`HEX 锁色` `文字渲染` · 4:5 · 2K

> 专为 Meta / Instagram 信息流投放设计的 4:5 转化广告图，内置卖点标注与留白区，出图即用。

<details>
<summary><b>📋 提示词</b></summary>

```text
High-converting DTC social media performance ad (4:5) for a minimalist ergonomic desk lamp. Clean warm off-white editorial background (#F8F7F4). Center-right: matte black anodized aluminum desk lamp (#18181B) casting a warm 3000K amber glow across a tidy walnut desk corner. Left side clean typography stack: bold sans-serif headline 'ZERO GLARE. PURE FOCUS.' in #111111, three crisp minimal checkmark callouts ('CRI 98+ True Color', 'Touchless Dimming', 'USB-C Power'), and a subtle pill badge at bottom-left reading '30-DAY HOME TRIAL' in #D97706. Balanced commercial hierarchy, zero clutter.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/ecommerce-marketing.json#ecom-dtc-performance-ad-split) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 瑞士现代主义粗野派建筑设计杂志封面排版

<img src="images/6a588d605e.webp" alt="瑞士现代主义粗野派建筑设计杂志封面排版" width="420">

`HEX 锁色` `文字渲染` · 3:4

> 3:4 国际建筑设计杂志封面：粗野派清水混凝土螺旋楼梯光影大片配合朱红色人物点缀，顶部粗黑无衬线刊头 MONOLITH 与左下瑞士网格导语印刷感极强。

<details>
<summary><b>📋 提示词</b></summary>

```text
Award-winning international architectural design magazine cover in Swiss modernist editorial style, 3:4 vertical. Full-bleed dramatic architectural photography of a monumental brutalist raw concrete spiral staircase bathed in sharp geometric afternoon sunlight and deep architectural shadows, with a solitary figure in a long vermilion-red coat ascending mid-frame for scale. Across the top edge, a bold ultra-clean condensed grotesk white masthead reads "MONOLITH" with subtle depth overlap behind the upper concrete arch. Below the masthead on the left in refined Swiss grid alignment: "ISSUE 14 · WINTER 2026". Lower-left structured cover lines in crisp white and warm vermilion (#E11D48) sans-serif: "CONCRETE & LIGHT", "Inside Tokyo's Quiet Megastructures", "Minimalist Studios of Zurich", "Plus: Tactile Material Archive". Lower-right small crisp white barcode block and "USD $18 / EUR €16". Kinfolk meets ArchDaily museum-grade editorial print design, crisp ink legibility, balanced negative space.
```

</details>

作者 [magiccodelab](https://github.com/magiccodelab) · 来源 [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts/blob/main/prompts/009-swiss-editorial-magazine-cover.json) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 精准 HEX 色号与字体锁控咖啡罐包装

<img src="images/861d76f5b1.webp" alt="精准 HEX 色号与字体锁控咖啡罐包装" width="420">

`HEX 锁色` `文字渲染` · 4:5 · 4K

> 将指定的品牌 HEX 色值与瑞士风格字体精准还原到磨砂铝制精品咖啡罐上，保证色差极低且文字清晰无乱码。

<details>
<summary><b>📋 提示词</b></summary>

```text
Studio product photography of a cylindrical matte specialty coffee tin standing on a neutral light gray plinth (#F3F4F6). Strict brand color locking: tin body in exact matte forest green (#14532D), minimalist front label band in warm cream (#FEF9C3), accent stripe in burnt terracotta (#C2410C). Typography rendered cleanly on the label using Helvetica Neue Bold for the brand name 'VERDANT ROAST' in #14532D, and IBM Plex Mono Regular for origin specs 'ETHIOPIA YIRGACHEFFE • WASHED • 250G' in #1F2937. Soft diffused studio box lighting, sharp focus on label ink texture, zero spelling errors.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/brand-control.json#brand-hex-coffee-packaging) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 中英双语京都宇治手作抹茶展览美术馆海报

<img src="images/a99fce17ec.webp" alt="中英双语京都宇治手作抹茶展览美术馆海报" width="420">

`HEX 锁色` `文字渲染` · 3:4

> 温润和纸纹理背景上融合英文衬线主标题、竖排宋体中文“宇治抹茶 · 秋季初摘”、朱红篆印“茶道”与黑乐茶碗静物摄影，中英文笔画工整零错字。

<details>
<summary><b>📋 提示词</b></summary>

```text
Refined contemporary bilingual exhibition poster celebrating Japanese Uji matcha craftsmanship, 3:4 vertical, warm textured Washi handmade paper background (#F5F1E8) with subtle thin olive-green editorial border lines. Center-lower focal photograph: overhead 30-degree studio still life of a handcrafted matte black Raku ceramic chawan tea bowl filled with vibrant velvety jade-green whisked matcha foam, resting beside a natural bamboo chasen whisk and a tiny mound of luminous ceremonial matcha powder on dark slate. Upper editorial typography grid with crisp alignment combining bold dark-forest serif English title "UJI MATCHA" and elegant vertical Chinese/Kanji characters "宇治抹茶 · 秋季初摘" in refined Song/Mincho serif, paired with a small vermilion-red traditional square seal stamp reading "茶道". Bottom clean horizontal footer strip with crisp small typography: "AUTUMN HARVEST 2026  |  KYOTO CRAFT EXHIBITION  |  京都宇治手作茶展". High-craft gallery print aesthetic, razor-sharp English and CJK character strokes, zero artifacts.
```

</details>

作者 [magiccodelab](https://github.com/magiccodelab) · 来源 [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts/blob/main/prompts/010-bilingual-kyoto-matcha-poster.json) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 新中式精品茶展极简排版海报

<img src="images/ad45d6f31c.webp" alt="新中式精品茶展极简排版海报" width="420">

`HEX 锁色` `文字渲染` · 3:4 · 4K

> 展示 Nano Banana 3 低错别字率的中文竖排排版能力，融合器物静物摄影、传统印章与留白美学。

<details>
<summary><b>📋 提示词</b></summary>

```text
Modern neo-Chinese minimalist exhibition poster (3:4) celebrating artisanal oolong tea. Warm rice-paper textured background (#F5F0E6). Lower center: macro studio photograph of a handcrafted celadon porcelain teacup emitting a wisp of delicate steam on a dark slate tray. Top-right vertical Chinese serif typography in ink black (#1C1917): '春山寻茶' in large Songti/Mingti typeface, accompanied by smaller vertical subtext '二零二六 · 东方茶器美学展' and a tiny vermilion red square seal stamp (#B91C1C). Bottom-left subtle English caption 'SPRING MOUNTAIN TEA EXHIBITION' in light tracking. Museum-grade editorial grid, crisp accurate Chinese strokes.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/multilingual-posters.json#poster-chinese-tea-editorial) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 中英混排 AI 开发者峰会主视觉海报

<img src="images/bb71e8382f.webp" alt="中英混排 AI 开发者峰会主视觉海报" width="420">

`HEX 锁色` `文字渲染` · 3:4 · 2K

> 在瑞士新粗野主义网格中实现醒目中文大字与英文科技信息的清晰混排，适合技术大会与社区活动宣发。

<details>
<summary><b>📋 提示词</b></summary>

```text
Contemporary Swiss neo-brutalist tech conference poster (3:4) with crisp Chinese-English bilingual typography. High-contrast off-white canvas (#FAFAFA) structured with thin 1px black grid lines (#111111) and electric cobalt accents (#2563EB). Top header row: '2026 SHANGHAI' left, 'DEC 18–20' right in JetBrains Mono. Center hero typography: bold Chinese Heiti headline '下一代视觉智能' stacked directly above 'NEXT-GEN VISUAL AI SUMMIT' in Helvetica Neue Bold. Lower half: abstract translucent 3D glass prism refracting blue light behind the grid. Bottom bar: '免费报名 · GETNANOBANANA3.COM'. Razor-sharp kerning and zero garbled characters.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/multilingual-posters.json#poster-bilingual-tech-summit) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 多轮服装替换（人脸与姿态零漂移）

<img src="images/c0c27d7bca.webp" alt="多轮服装替换（人脸与姿态零漂移）" width="420">

`HEX 锁色` `多图参考` · 3:4 · 2K

> 在电商换装多轮编辑中仅替换模特外套，严格锁定人物五官、发丝、站姿与街景背景，避免前代常见的人脸崩坏。

<details>
<summary><b>📋 提示词</b></summary>

```text
Edit the uploaded street-style portrait by isolating ONLY the model's outer jacket. Replace the denim jacket with a tailored oversized charcoal wool trench coat (#27272A) with matte horn buttons and natural shoulder drape. Strictly preserve the model's exact face, expression, hairstyle, hands, white t-shirt underneath, trousers, pose, and the blurred Tokyo street background with identical natural overcast lighting.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/precision-editing.json#edit-multi-turn-fashion-lookbook) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 等距视角独立游戏道具：炼金药水瓶

<img src="images/c8ccbcdada.webp" alt="等距视角独立游戏道具：炼金药水瓶" width="420">

`HEX 锁色` `透明` · 1:1 · 2K

> 直接输出带半透明玻璃质感与发光药液的 RPG 背包道具，精准处理透明玻璃边缘的 Alpha 通道，适配 Unity / Godot。

<details>
<summary><b>📋 提示词</b></summary>

```text
Hand-painted stylized 2.5D RPG game inventory item: an ornate crystal alchemist potion flask filled with swirling bioluminescent emerald liquid (#10B981), sealed with a wax-dipped cork stopper and tiny brass rune tag. Crisp readable silhouette, warm top-left key light, subtle internal glow, centered with 10% margin on a pure transparent RGBA background. No ground shadow, game-engine ready sprite asset.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/transparent-rgba.json#rgba-isometric-rpg-prop) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 企业级品牌发布会主题封面页

<img src="images/d0f0f84da4.webp" alt="企业级品牌发布会主题封面页" width="420">

`HEX 锁色` `文字渲染` · 16:9 · 2K

> 严格按企业 VI 色板与指定衬线/无衬线字体搭配生成的 16:9 发布会封面，适合 Pitch Deck 与产品 Keynote。

<details>
<summary><b>📋 提示词</b></summary>

```text
Minimalist executive keynote title slide (16:9) with strict brand guidelines. Background: solid deep midnight navy (#0A192F) with a subtle architectural glass refraction light beam on the right side in electric cyan (#38BDF8). Left-aligned typography grid: headline 'Q4 PRODUCT ROADMAP' in Playfair Display Bold (#F8FAFC), subheadline 'Building Structured Visual Intelligence' in Inter Medium (#94A3B8), and small pill badge 'CONFIDENTIAL • 2026' bordered in #38BDF8 at top-left. Generous Swiss-grid margins, razor-sharp kerning, clean presentation-ready layout.
```

</details>

作者 GetNanoBanana3 · 来源 [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/brand-control.json#brand-keynote-title-slide) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

## 最新收录

### Convert a map pin into an isometric landmark

<details>
<summary><b>📋 提示词</b></summary>

```text
この場所を使って、ランドマークをアイソメトリック画像（建物のみ）にし、ゲーム『Theme Park』のスタイルで作成してください。
```

</details>

作者 [@tetumemo](https://x.com/tetumemo) · 来源 [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/convert-a-map-pin-into-an-isometric-landmark-c063.md) (CC-BY-4.0) · [原帖](https://x.com/tetumemo/status/2130457122223837379) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Infographic card: stay hydrated

`SVG` `文字渲染`

<details>
<summary><b>📋 提示词</b></summary>

```text
Clean infographic-style card for social media about drinking water. A title at the top reads "STAY HYDRATED". Below it, three evenly spaced rows, each with a simple flat icon on the left and a short label on the right: a water glass with "8 GLASSES A DAY", a sun with "MORE WHEN IT'S HOT", and a lemon slice with "ADD SOME FRUIT". Soft aqua and white palette, rounded sans-serif type, plenty of white space, flat vector style. No other text.
```

</details>

作者 xianzhi2023 · 来源 [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#hydration-infographic-card) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Golden hour portrait in a sunflower field

<details>
<summary><b>📋 提示词</b></summary>

```text
Outdoor portrait of a man in his thirties with vitiligo patches on his face and hands, laughing naturally as he stands among tall sunflowers at golden hour. He wears a faded olive work shirt and a straw hat pushed back. Low warm backlight creates a glowing rim around him, the sunflowers fade into soft bokeh behind. 85mm lens, natural skin texture, true-to-life color, an honest joyful mood.
```

</details>

作者 xianzhi2023 · 来源 [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#sunflower-field-golden-hour-portrait) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Sprite sheet: 3x3 jumping animation grid

<details>
<summary><b>📋 提示词</b></summary>

```text
Sprite sheet of a jumping illustration, 3x3 grid, white background, sequence,
frame-by-frame animation, square aspect ratio.
```

</details>

作者 [Google (Google Gemini cookbook — Get Started with Nano Banana)](https://github.com/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) · 来源 [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts#g-81) (Apache-2.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### 凌晨三点面包房 6 格电影分镜表（严格锁定角色与冷暖光影连贯性）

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

<details>
<summary><b>📋 提示词</b></summary>

```text
Create a 2 by 2 grid showing this exact sneaker in four colorways: all white, sage green, navy blue and sand beige. Same shoe shape, materials, angle, lighting and light grey background in every cell. No text, no logos.
```

</details>

作者 xianzhi2023 · 来源 [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#edit-product-colorways-grid) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Edit: swap the model, keep the outfit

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

### WPA 复古美国国家公园丝网印刷风景海报

`8K` `SVG` `文字渲染` `超分` · 16:9 · 8K

> 以焦橙、鼠尾草绿与海军蓝限定三色呈现壮阔山峦、空气透视层次、细腻丝网印墨肌理与复古粗体标题。

<details>
<summary><b>📋 提示词</b></summary>

```text
WPA National Park poster style, flat vector illustration, majestic mountain landscape, limited color palette of burnt orange, sage green, and navy blue, screen print texture, bold vintage typography, hazy atmospheric perspective, heroic and timeless
```

</details>

作者 [2slides Community](https://github.com/2slides/awesome-nano-banana-ppt-prompts) · 来源 [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts#wpa-national-park-vintage-screenprint-poster) (CC-BY-4.0) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Edit: product held in hand

<details>
<summary><b>📋 提示词</b></summary>

```text
Show this exact serum bottle held in a woman's hand above a white bathroom sink, soft morning light from a window, folded towels and a small plant softly blurred in the background, lifestyle product photo. Keep the bottle, label and dropper exactly as they are.
```

</details>

作者 xianzhi2023 · 来源 [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#edit-product-in-hand) (MIT) · 👉 **[在 Nor Canvas 里试试](https://norcanvas.com/zh/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

## 分类导航

- [🧩 图层拆分](categories/layers.zh.md) - 查看本分类全部 72 个案例 →
- [🫧 透明 PNG 与贴纸](categories/transparent.zh.md) - 查看本分类全部 46 个案例 →
- [🔤 可编辑 SVG、字体与 HEX 配色](categories/svg-typography.zh.md) - 查看本分类全部 65 个案例 →
- [🎯 精准编辑与蒙版](categories/editing.zh.md) - 查看本分类全部 95 个案例 →
- [🧑‍🎨 角色与多图一致性](categories/character.zh.md) - 查看本分类全部 29 个案例 →
- [🖼️ 海报与版式](categories/posters.zh.md) - 查看本分类全部 30 个案例 →
- [🛍️ 产品与电商](categories/product.zh.md) - 查看本分类全部 31 个案例 →
- [📊 信息图、UI 与图解](categories/infographics-ui.zh.md) - 查看本分类全部 40 个案例 →
- [📷 摄影与人像](categories/photography.zh.md) - 查看本分类全部 81 个案例 →
- [🧊 3D、等距与插画](categories/illustration-3d.zh.md) - 查看本分类全部 25 个案例 →
- [🎮 游戏素材与 Live2D](categories/game-assets.zh.md) - 查看本分类全部 12 个案例 →
- [💬 漫画与分镜](categories/comics.zh.md) - 查看本分类全部 34 个案例 →
- [🔭 8K 与超分](categories/upscale-8k.zh.md) - 查看本分类全部 8 个案例 →
- [✨ 更多案例](categories/other.zh.md) - 查看本分类全部 27 个案例 →

## 来源与致谢

| 仓库 | 许可证 | 收录方式 | 案例数 |
|---|---|---|---|
| [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts) | MIT | 全文 | 10 / 0 |
| [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts) | MIT | 全文 | 24 / 0 |
| [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts) | MIT | 全文 | 75 / 0 |
| [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts) | CC-BY-4.0 | 全文 | 113 / 0 |
| [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library) | CC-BY-4.0 | 全文 | 61 / 0 |
| [RaphaelAI-OpenLab/awesome-nano-banana-3-prompts](https://github.com/RaphaelAI-OpenLab/awesome-nano-banana-3-prompts) | MIT (own templates only) | 全文 + 仅链接 | 8 / 2 |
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
