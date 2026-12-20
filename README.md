# Awesome Nano Banana 3 Prompts

**English** · [简体中文](README_zh.md)

[![Cases](https://img.shields.io/badge/cases-920-FACC15)](data/prompts.json) [![Sync](https://github.com/xianyu110/awesome-nano-banana-3-prompts/actions/workflows/sync.yml/badge.svg)](https://github.com/xianyu110/awesome-nano-banana-3-prompts/actions/workflows/sync.yml) [![Model](https://img.shields.io/badge/model-gemini--nano--banana--3-4285F4)](https://norcanvas.com) [![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

A curated, auto-updated collection of the best **Nano Banana 3** (Google `gemini-nano-banana-3`, released 2026-12-08) prompts and cases, merged from every public NB3 prompt library on GitHub - deduplicated, categorized and credited. A GitHub Action pulls new cases from each source every day.

> 🍌 **Try any prompt on [Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)** - an infinite canvas for AI images with Nano Banana 3 (1K-8K, layers, transparent PNG) built in. Browse 3,700+ more prompts in the [Nor Canvas prompt library](https://norcanvas.com/prompts?utm_source=github&utm_medium=awesome-nano-banana-3-prompts).

_920 cases · 573 with full prompts · 16 sources · updated 2026-12-19_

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
| [🧩 Layer decomposition](categories/layers.md) | 88 |
| [🫧 Transparent PNG & stickers](categories/transparent.md) | 50 |
| [🔤 Editable SVG, typography & HEX](categories/svg-typography.md) | 106 |
| [🎯 Precision editing & masks](categories/editing.md) | 113 |
| [🧑‍🎨 Characters & multi-reference consistency](categories/character.md) | 68 |
| [🖼️ Posters & editorial](categories/posters.md) | 44 |
| [🛍️ Product & e-commerce](categories/product.md) | 37 |
| [📊 Infographics, UI & diagrams](categories/infographics-ui.md) | 66 |
| [📷 Photography & portraits](categories/photography.md) | 174 |
| [🧊 3D, isometric & illustration](categories/illustration-3d.md) | 38 |
| [🎮 Game assets & Live2D](categories/game-assets.md) | 28 |
| [💬 Comics & storyboards](categories/comics.md) | 38 |
| [🔭 8K & upscaling](categories/upscale-8k.md) | 8 |
| [✨ More cases](categories/other.md) | 62 |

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

### Staircase flash portrait

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/c4ea9de55e.jpg" alt="Staircase flash portrait" width="420">

`layers` `multi-ref` `text-render` `transparent` `upscale`

<details>
<summary><b>📋 Prompt</b></summary>

```text
{
  "prompt": {
    "image_type": "Ultra-photorealistic direct-flash lifestyle fashion photograph, authentic Instagram nightlife photography, luxurious indoor setting, natural consumer digital camera aesthetic.",
    "aspect_ratio": "2:3",
    "orientation": "Vertical portrait",
    "subject": {
      "description": "An attractive adult woman in her mid-twenties standing beside an illuminated wooden staircase inside a sophisticated modern interior, with warm golden-tan skin, long dark brown wavy hair, defined feminine facial features and a naturally curvy figure.",
      "face": {
        "shape": "Defined oval face with softly sculpted cheekbones, a tapered jawline and a delicate rounded chin.",
        "eyes": "Almond-shaped light hazel-green eyes with subtly lifted outer corners, looking directly into the camera.",
        "eyebrows": "Full dark brown eyebrows with a defined natural arch, softly feathered inner edges and visible individual hairs.",
        "nose": "Slender straight nose with a narrow bridge, softly rounded tip and subtle natural contouring.",
        "lips": "Full, naturally shaped lips with a defined cupid's bow, warm rosy-nude lipstick and a glossy satin finish.",
        "expression": "Relaxed, confident expression with closed lips, direct eye contact and a subtle hint of a smile.",
        "skin": "Warm golden olive-tan complexion with realistic pores, fine skin texture, subtle tonal variation and natural highlights from the frontal camera flash.",
        "facial_proportions": "Balanced, realistic facial proportions with prominent cheekbones, naturally defined lips and softly feminine contours."
      },
      "makeup": {
        "style": "Polished warm-toned soft-glam evening makeup.",
        "foundation": "Medium-coverage satin-finish foundation matching the subject's natural golden-tan complexion.",
        "contour": "Subtle warm brown contouring beneath the cheekbones, around the forehead and along the jawline.",
        "blush": "Soft peachy-pink blush blended naturally across the cheeks.",
        "highlighter": "Restrained champagne-toned highlights along the cheekbones and nose bridge.",
        "eyeshadow": "Soft neutral taupe and warm brown eyeshadow with gently blended outer corners.",
        "eyeliner": "Precisely applied black winged eyeliner with elongated, upward-pointing outer corners.",
        "eyelashes": "Long, dark, curled eyelashes with realistic separation and natural-looking volume.",
        "lips": "Warm rosy-nude lipstick with subtle brown lip liner and a glossy reflective finish.",
        "finish": "Sophisticated evening makeup with realistic skin texture rather than an excessively airbrushed appearance."
      },
      "hair": {
        "color": "Deep chocolate brown, nearly espresso black in the shadows, with subtle warm brown highlights.",
        "length": "Long hair extending below the chest and toward the middle of the torso.",
        "style": "Voluminous layered blowout with soft, loose waves and natural face-framing layers.",
        "parting": "Clean center part with a subtle natural irregularity.",
        "crown": "Smooth, naturally lifted roots with moderate volume around the top and sides of the head.",
        "texture": "Thick, silky hair with visible individual strands, realistic shine and softly flowing waves.",
        "placement": "Hair frames both sides of the face, with the majority of its visible volume cascading over the shoulder on the right side of the image. The opposite side rests behind the shoulder and partially along the upper chest.",
        "ends": "Softly layered, naturally curved ends with subtle variation in direction.",
        "details": "Fine individual strands around the hairline, natural flyaways and restrained flash reflections."
      },
      "body": {
        "build": "Naturally curvy feminine physique with realistic adult human proportions.",
        "shoulders": "Bare, relaxed shoulders with subtle natural definition.",
        "collarbones": "Softly visible collarbones illuminated by direct frontal flash.",
        "arms": "Naturally proportioned arms with realistic skin texture and softly defined contours.",
        "waist": "Defined waist emphasized by the fitted silhouette of the dress.",
        "hips": "Naturally curved hips with a slight lateral shift toward the right side of the image.",
        "posture": "Relaxed upright standing posture with a subtle S-shaped silhouette created by the natural shift of the hips.",
        "skin_finish": "Natural warm skin tones with realistic flash highlights, soft shadows and no excessive skin smoothing."
      }
    },
    "outfit": {
      "dress": {
        "type": "Fitted strapless bodycon dress.",
        "primary_color": "Clean, luminous neutral white.",
        "secondary_color": "Soft pastel pink and subtle rose-pink sparkles.",
        "material": "High-quality opaque stretch-knit fabric containing finely distributed pink glitter threads and tiny reflective pink shimmer particles.",
        "fabric_texture": "Fine, subtly ribbed textile texture matching the original gray dress, with delicate pink sparkles integrated into the fabric.",
        "sparkle_design": {
          "type": "Fine micro-glitter and subtle reflective pink metallic threads woven throughout the white fabric.",
          "color": "A combination of blush pink, baby pink and restrained rose-pink highlights.",
          "size": "Extremely small, delicate reflective particles rather than large sequins or oversized rhinestones.",
          "distribution": "Evenly distributed across the entire dress, with subtle natural variations in sparkle visibility according to the direction of the camera flash.",
          "density": "Moderate sparkle density, allowing the clean white base fabric to remain clearly visible.",
          "reflection": "Tiny realistic pink points of reflected light, particularly across the upper torso, waist and curved areas of the hips facing the camera.",
          "appearance": "Elegant shimmering eveningwear fabric with sophisticated pink glitter detailing, not a costume or heavily sequined party dress."
        },
        "neckline": "Straight horizontal strapless neckline with a narrow matching white stitched upper edge.",
        "construction": "Minimalist continuous bodycon construction without separate cups, visible boning, decorative panels or prominent seams.",
        "fit": "Close-fitting silhouette that naturally follows the contours of the torso, waist and hips.",
        "waist": "Fitted through the waist with realistic fabric tension and subtle horizontal folds.",
        "length": "Long fitted dress extending beyond the lower edge of the photograph, with the hemline not visible.",
        "straps": "Completely strapless, leaving both shoulders exposed.",
        "fabric_behavior": "Natural horizontal and diagonal tension folds around the waist, lower torso and hips, accurately matching the original reference dress.",
        "opacity": "Completely opaque white fabric with no transparency under direct flash.",
        "finish": "Soft matte white textile base combined with delicate reflective pink shimmer.",
        "branding": "No visible logos, lettering, graphics or branding.",
        "restrictions": "No oversized sequins, dangling crystals, floral decorations, shoulder straps, sleeves, cutouts, lace, bows or changes to the original dress silhouette."
      }
    },
    "accessories": {
      "necklace": {
        "type": "Delicate minimalist chain necklace.",
        "material": "Fine gold-toned metallic chain.",
        "pendant": "Small round clear crystal pendant with a subtle silver-toned setting.",
        "placement": "Centered naturally below the collarbones and above the dress neckline.",
        "reflection": "A small, concentrated white highlight from the direct camera flash."
      },
      "bracelets": {
        "left_side_of_image": "Thin delicate gold-toned bracelet around the wrist.",
        "right_side_of_image": "Fine gold-toned chain bracelet resting loosely around the wrist.",
        "style": "Minimalist jewelry with subtle realistic metallic reflections."
      },
      "earrings": {
        "type": "Tiny understated metallic stud earrings.",
        "visibility": "Mostly concealed beneath the long dark hair, with a small reflective detail visible near one ear."
      },
      "nails": {
        "shape": "Long, tapered almond-shaped manicured nails.",
        "color": "Soft blush pink with a natural translucent nude undertone.",
        "finish": "Glossy polished finish with subtle reflections from the camera flash."
      },
      "other_accessories": "No visible handbag, sunglasses, belt or additional accessories."
    },
    "pose": {
      "body_position": "Standing upright beside the wooden staircase, with the torso facing almost directly toward the camera.",
      "head": "Head tilted very slightly toward the right side of the image.",
      "chin": "Held naturally level with a subtle downward inclination.",
      "gaze": "Direct eye contact with the camera lens.",
      "shoulders": "Relaxed bare shoulders with subtle natural asymmetry.",
      "torso": "Facing forward with a slight natural rotation through the waist.",
      "hips": "Shifted slightly toward the right side of the photograph, creating a gently curved standing silhouette.",
      "arm_on_left_side_of_image": {
        "position": "Bent at the elbow and raised toward the upper torso.",
        "elbow": "Extending outward and slightly downward toward the left edge of the frame.",
        "forearm": "Angled inward and upward toward the top edge of the dress.",
        "hand": "Lightly gripping the upper-left edge of the strapless dress.",
        "fingers": "Naturally curled around the fabric with the thumb positioned near the upper neckline and the pink manicured nails visible."
      },
      "arm_on_right_side_of_image": {
        "position": "Bent at the elbow with the forearm angled inward toward the upper torso.",
        "elbow": "Positioned slightly outward from the waist.",
        "hand": "Lightly gripping the upper-right edge of the dress neckline.",
        "fingers": "Naturally curved around the fabric, mirroring the general gesture of the opposite hand.",
        "wrist": "Relaxed, with the thin gold bracelet clearly visible."
      },
      "hand_interaction": "Both hands gently hold the outer edges of the strapless neckline, creating subtle realistic fabric tension without significantly changing the position or coverage of the dress.",
      "overall_feeling": "Confident, relaxed and spontaneously glamorous evening fashion pose captured during a casual night out."
    },
    "environment": {
      "location": "Interior of a luxurious modern building, upscale restaurant, private residence or sophisticated hospitality venue.",
      "architecture_style": "Minimalist contemporary interior with dark textured walls, warm natural wood and integrated architectural lighting.",
      "staircase": {
        "position": "Occupies the entire left side of the photograph, extending from the lower-left foreground upward toward the upper-left background.",
        "material": "Warm medium-brown natural wood with clearly visible wood grain.",
        "step_design": "Wide rectangular wooden stair treads with dark narrow front edges.",
        "risers": "Vertically fluted wooden risers composed of tightly spaced narrow vertical grooves.",
        "lighting": "Concealed warm golden LED lighting beneath the front edge of each wooden stair tread.",
        "light_effect": "Creates a repeating pattern of warm horizontal illuminated lines and vertically textured golden risers.",
        "perspective": "Large clearly visible steps in the lower-left foreground, becoming smaller and more compressed as the staircase ascends into the darker background.",
        "condition": "Clean, well-maintained premium wooden finishes with natural grain and subtle surface variation."
      },
      "wall": {
        "material": "Dark textured plaster or microcement wall.",
        "color": "Deep warm charcoal-gray, muted taupe and subtle earthy brown undertones.",
        "texture": "Matte, subtly mottled surface with realistic fine irregularities.",
        "placement": "Occupies most of the upper half and right side of the photograph.",
        "lighting": "Dim overall illumination with a brighter patch near the subject from the direct frontal camera flash.",
        "appearance": "Minimalist uninterrupted architectural surface with no paintings, decorations, signage or visible fixtures."
      },
      "handrail": {
        "material": "Thick natural medium-brown wood with a visibly textured grain.",
        "shape": "Straight rectangular wall-mounted handrail with softly finished edges.",
        "direction": "Runs diagonally from the upper-left edge of the image toward the lower-right edge, following the angle of the staircase.",
        "position": "Passes behind the subject around shoulder and waist level, partially obscured by her body and hair.",
        "lighting": "A thin continuous strip of concealed warm amber LED lighting runs along the underside of the wooden handrail.",
        "reflection": "Soft golden light spills naturally onto the surrounding dark wall.",
        "details": "Realistic wood grain, subtle joints and darker shadowed upper surfaces."
      },
      "left_background": {
        "material": "Dark bronze-brown wall panels beside the ascending staircase.",
        "appearance": "Subtle reflective surfaces catching soft horizontal reflections from the illuminated wooden stairs.",
        "details": "Narrow vertical panel joints and naturally fading warm reflections."
      },
      "background_details": {
        "people": "No other people visible.",
        "furniture": "No visible furniture.",
        "decorations": "No artwork, plants, signs or decorative objects.",
        "windows": "No visible windows or exterior daylight.",
        "atmosphere": "Quiet, intimate, dimly lit and luxurious indoor evening environment."
      }
    },
    "composition": {
      "framing": "Vertical medium-length lifestyle portrait showing the subject from the top of her head down to approximately mid-thigh level.",
      "aspect_ratio": "2:3 vertical portrait.",
      "subject_position": "Centered horizontally with a slight shift toward the right half of the frame.",
      "head_position": "The top of the subject's head begins approximately 18 percent down from the upper edge of the image.",
      "face_position": "The center of the face is positioned approximately 54 percent across the image width and 30 percent down from the top.",
      "headroom": "Substantial dark architectural negative space above the subject's head.",
      "subject_scale": "The visible subject occupies approximately 82 percent of the total image height.",
      "horizontal_scale": "The subject occupies approximately 63 percent of the image width at the widest point created by the elbows.",
      "bottom_crop": "The fitted white dress extends beyond the bottom edge of the photograph, with the hemline remaining outside the frame.",
      "left_background": "Warm illuminated wooden stairs with vertically fluted risers and dark side-wall panels.",
      "right_background": "Dark textured plaster wall and the descending diagonal wooden handrail.",
      "upper_background": "Large uninterrupted area of dark gray-brown wall above the subject.",
      "leading_lines": "Strong diagonal wooden handrail leading from the upper-left corner behind the subject toward the lower-right corner, balanced by the repeated horizontal lines of the illuminated stair treads.",
      "visual_priority": "The woman's face is the primary focal point, followed by her long dark hair, shimmering white-and-pink dress and symmetrical hand gesture.",
      "contrast": "The luminous white dress creates a strong but natural tonal contrast against the dark architectural background and warm wooden staircase.",
      "perspective": "Natural straight-on portrait perspective with subtle consumer-camera lens characteristics.",
      "overall_style": "Authentic nightlife fashion photograph with a deliberately simple composition and visually rich architectural lighting."
    },
    "camera": {
      "device": "Modern smartphone rear-facing camera or compact consumer digital camera with built-in direct flash.",
      "lens": "Approximately 28-35mm full-frame equivalent focal length.",
      "camera_position": "Directly in front of the subject with a very slight lateral offset.",
      "camera_height": "Approximately at the subject's upper chest to shoulder level.",
      "camera_distance": "Approximately 1.5 to 2 meters from the subject.",
      "camera_angle": "Nearly straight-on with minimal downward or upward tilt.",
      "aperture": "Approximately f/2.8 to f/4.",
      "shutter_speed": "Approximately 1/60 to 1/125 second.",
      "iso": "Approximately ISO 200-400.",
      "flash": "Direct on-camera frontal flash enabled.",
      "focus": "Precise focus on the subject's eyes, facial features, hair and hands.",
      "depth_of_field": "Moderately deep depth of field, keeping the surrounding staircase, handrail and wall clearly recognizable.",
      "background_sharpness": "Natural architectural detail without artificial portrait-mode blur.",
      "image_processing": "Restrained digital sharpening, realistic contrast, subtle natural compression and minimal computational HDR.",
      "image_quality": "High-resolution photographic detail with the recognizable imperfections of a genuine spontaneous evening photograph."
    },
    "lighting": {
      "primary_light": {
        "source": "Direct built-in camera flash positioned close to the camera lens.",
        "direction": "Straight frontal illumination with a very subtle offset.",
        "quality": "Relatively hard, direct photographic flash with rapid light falloff into the surrounding environment.",
        "intensity": "Strong enough to illuminate the subject clearly while preserving the dark atmospheric background.",
        "effect": "Creates bright skin highlights, clearly defined facial details, visible textile texture and pronounced separation between the subject and the dim interior."
      },
      "secondary_light": {
        "source": "Concealed warm LED lighting integrated into the wooden staircase.",
        "color_temperature": "Approximately 2400-2800 Kelvin.",
        "direction": "Warm light emitted downward from beneath each stair tread.",
        "effect": "Illuminates the vertically grooved wooden risers and creates a repeating golden architectural lighting pattern."
      },
      "accent_light": {
        "source": "Continuous concealed LED strip beneath the wooden handrail.",
        "color": "Warm amber-gold.",
        "effect": "Produces a thin luminous diagonal line and gentle warm light spill onto the dark wall behind the subject."
      },
      "ambient_light": {
        "type": "Very subdued warm indoor ambient lighting.",
        "intensity": "Low, allowing the upper background to remain dark and atmospheric."
      },
      "facial_highlights": "Natural direct-flash highlights across the forehead, nose bridge, cheeks and glossy lips.",
      "skin_shadows": "Defined but realistic shadows beneath the chin, around the collarbones, beneath the arms and along the sides of the torso.",
      "hair_lighting": "Subtle frontal flash reflections across the dark brown waves, with deep natural shadows between the individual sections of hair.",
      "background_shadow": "A distinct natural shadow cast by the subject onto the wall immediately behind her and toward the right side of the photograph.",
      "dress_lighting": {
        "white_fabric": "Preserve the clean white color and fine textile texture without clipping or blowing out the highlights.",
        "pink_sparkles": "Individual pink micro-glitter particles catch the frontal camera flash at slightly different angles, producing tiny realistic reflective highlights.",
        "shadows": "Maintain subtle gray and warm beige shadows within the natural folds and curved areas of the dress.",
        "reflection_behavior": "Sparkles must follow the physical orientation and curvature of the fabric rather than appearing as randomly placed digital effects.",
        "restriction": "No artificial starburst effects, glowing particles, magical light effects or exaggerated lens flares."
      },
      "contrast": "Strong natural contrast between the flash-illuminated subject and the darker architectural environment.",
      "exposure": "Balanced subject exposure with preserved facial highlights, skin texture and white fabric detail.",
      "restrictions": "No studio softboxes, beauty ring lights, artificial cinematic rim lighting or bright daylight."
    },
    "color_grading": {
      "style": "Authentic warm indoor direct-flash nightlife photography with slightly nostalgic compact digital camera characteristics.",
      "skin_tones": "Rich golden tan, warm olive and natural peach-bronze undertones.",
      "hair_tones": "Deep chocolate brown, espresso and soft natural black.",
      "dress_base": "Luminous neutral white with realistic warm-gray shadows.",
      "dress_sparkles": "Delicate blush pink, pastel baby pink and subtle reflective rose-pink accents.",
      "wall_tones": "Dark charcoal-gray, muted taupe and subdued earthy brown.",
      "wood_tones": "Rich natural walnut brown and warm amber.",
      "architectural_lighting": "Concentrated golden-yellow and amber highlights.",
      "saturation": "Moderate natural saturation with restrained pink accents and rich warm architectural lighting.",
      "contrast": "Medium-high contrast with naturally deep shadows and realistic direct-flash highlights.",
      "black_levels": "Deep dark tones with preserved texture in the hair and background.",
      "white_balance": "Neutral frontal flash balanced against warm tungsten-like architectural lighting.",
      "highlights": "Bright but controlled, preserving detail in the white dress, skin and reflective jewelry.",
      "grain": "Very subtle natural digital noise in the darker areas of the background.",
      "sharpness": "Natural consumer-camera sharpness with visible fabric texture, fine hair strands and realistic facial detail.",
      "finish": "Genuine social media evening photograph without excessive retouching, cinematic filters or artificial color manipulation."
    },
    "realism_requirements": {
      "facial_accuracy": "Preserve the reference subject's facial structure, eye shape, eye color, eyebrow shape, makeup, lip proportions, expression and direct gaze as closely as possible.",
      "skin": "Render realistic human skin with fine pores, subtle texture, natural color variation and physically believable flash reflections.",
      "hair": "Preserve the exact center-parted hairstyle, dark brown color, natural volume, loose waves and placement over the shoulder.",
      "anatomy": "Maintain realistic adult body proportions, natural shoulder alignment, believable arm positioning and consistent human anatomy.",
      "hands": "Render five anatomically accurate fingers on each hand, realistic joints, natural fingernails and believable interaction with the dress fabric.",
      "fabric": "Preserve the original dress's stretch-knit construction, fitted silhouette, straight strapless neckline and natural tension folds while changing its color and adding delicate pink shimmer.",
      "sparkles": "Integrate the pink glitter physically into the white textile. Each reflective particle must respond naturally to the frontal flash, fabric curvature and surrounding shadows.",
      "jewelry": "Render the delicate necklace, small crystal pendant and thin bracelets with physically accurate metallic reflections.",
      "architecture": "Maintain consistent stair dimensions, realistic wood grain, vertical fluting, diagonal handrail geometry and physically coherent architectural lighting.",
      "shadows": "Preserve the original hard frontal flash shadow behind the subject and natural shadow distribution throughout the environment.",
      "photographic_quality": "The final image must look indistinguishable from a genuine candid nighttime fashion photograph rather than an AI-generated editorial or digital render."
    },
}
```

</details>

By [@filipugc](https://x.com/filipugc) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1411.md) (CC-BY-4.0) · [Original post](https://x.com/filipugc/status/2133190368703492145) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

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

### Structured phone portrait

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/e07af5c4-693458.jpg" alt="Structured phone portrait" width="420">

`hex-lock` `layers` `text-render` `transparent`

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

### Direct flash at night

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/a0084d6de5.jpg" alt="Direct flash at night" width="420">

`hex-lock` `layers` `multi-ref` `upscale`

<details>
<summary><b>📋 Prompt</b></summary>

```text
{
  "image_type": "Ultra-photorealistic nighttime fashion lifestyle portrait captured with direct on-camera flash inside a dimly illuminated social venue. Authentic social media photography featuring sophisticated evening styling, realistic skin texture, pronounced frontal flash illumination, deep background shadows and subtle consumer digital-camera imperfections.",
  "aspect_ratio": "9:14 vertical",
  "reference_instructions": {
    "primary_goal": "Recreate the reference photograph as closely as possible, preserving the original facial appearance, sleek hairstyle, seated posture, hand placement, clothing construction, jewelry, camera perspective, background environment and lighting.",
    "clothing_modification": "Replace the original black floral lace outfit with a sophisticated deep forest-green floral lace outfit.",
    "color_reference": "#183D30",
    "preservation": "Only recolor the original black garment fabric, lace, shoulder straps and structural seams. Preserve the original jewelry colors, skin complexion, hairstyle, chair, background and overall photographic color grading."
  },
  "subject": {
    "description": "Young adult woman with warm golden-bronze skin, sleek dark brunette hair, light hazel-green eyes and elegantly defined facial features, seated in a rounded white lounge chair inside a dimly illuminated nightlife venue.",
    "face": {
      "shape": "Soft elongated oval face with prominent cheekbones, a gently tapered jawline and softly rounded chin.",
      "eyes": "Almond-shaped light hazel-green eyes with subtle gray undertones, realistic camera-flash catchlights and direct eye contact with the camera.",
      "eyebrows": "Full medium-dark brown eyebrows with softly angular arches, precisely groomed edges and naturally feathered individual hairs.",
      "nose": "Slim straight nose with a delicately defined bridge, softly rounded tip and noticeable natural flash highlights.",
      "lips": "Full naturally shaped lips with a defined Cupid's bow, slightly fuller lower lip, muted caramel-nude coloring and a delicate satin-gloss finish.",
      "expression": "Calm, composed and serious expression with gently closed lips, relaxed facial muscles and confident direct eye contact.",
      "skin": "Rich warm golden-bronze complexion with subtle peach and reddish undertones, realistic pores, delicate natural imperfections and authentic tonal variations.",
      "cheeks": "Softly sculpted cheekbones with noticeable warm rosy-peach blush and subtle luminous highlights.",
      "facial_details": "Natural facial asymmetry, fine under-eye texture, subtle redness around the nose tip and realistic dimensional shadows around the jawline.",
      "critical_requirement": "Preserve the original facial proportions, light hazel-green eyes, neutral closed-mouth expression and warm bronze complexion. Avoid excessive facial smoothing, exaggerated features or artificial beauty-filter effects."
    },
    "makeup": {
      "style": "Sophisticated warm-toned evening soft-glam makeup with a luminous bronzed finish.",
      "foundation": "Medium-coverage warm caramel foundation with a natural satin finish that preserves realistic skin texture.",
      "eyeshadow": "Softly blended muted taupe, champagne beige and warm brown eyeshadow, with slightly darker definition around the outer corners.",
      "eyeliner": "Delicate black definition along the upper lash line without an exaggerated elongated wing.",
      "eyelashes": "Long individually defined curled dark eyelashes with noticeable volume and natural upward separation.",
      "lower_lashes": "Fine naturally defined lower eyelashes.",
      "eyebrows": "Carefully groomed medium-dark brown eyebrows with softly feathered inner sections.",
      "blush": "Warm rosy-pink blush across the upper cheeks and subtle natural redness across the nose.",
      "bronzer": "Soft golden-brown definition around the forehead, temples, cheekbones and jawline.",
      "highlighter": "Pronounced luminous highlights across the center of the forehead, nose bridge, upper cheekbones and chin.",
      "lip_makeup": "Muted brown-nude lip liner blended into soft caramel-pink lipstick with delicate glossy reflections.",
      "overall_finish": "Elegant evening makeup with realistic cosmetic texture, natural dimensionality and a slightly glossy appearance under direct camera flash."
    },
    "hair": {
      "primary_color": "Deep natural espresso brown, almost black.",
      "secondary_colors": "Extremely subtle warm chocolate-brown reflections visible beneath the direct camera flash.",
      "texture": "Naturally smooth straight hair with a tightly styled polished finish.",
      "hairstyle": "Elegant slicked-back hairstyle secured into a compact bun or ponytail behind the head.",
      "parting": "Precise narrow center part beginning at the middle of the forehead and extending backward toward the crown.",
      "roots": "Smooth dark brunette roots arranged tightly against the scalp.",
      "sides": "Hair pulled neatly backward around both temples, leaving the ears and facial contours exposed.",
      "crown": "Smooth rounded silhouette following the natural curvature of the head without excessive height or volume.",
      "rear_section": "Secured portion of the hairstyle remains mostly concealed behind the head.",
      "hairline": "Realistic natural hairline with fine baby hairs and subtle irregularities.",
      "details": "Individually visible fine strands, realistic scalp transitions and restrained glossy flash reflections following the direction of the slicked-back hair.",
      "critical_requirement": "Preserve the original sleek center-parted dark hairstyle. Do not introduce loose flowing hair, face-framing curls, excessive crown volume or a visibly oversized bun."
    },
    "physique": {
      "body_type": "Naturally athletic adult feminine physique with realistic anatomical proportions.",
      "shoulders": "Naturally rounded shoulders with relaxed positioning and subtle muscular definition.",
      "arms": "Naturally toned arms with realistic muscle contours and joint positioning.",
      "waist": "Naturally defined waist emphasized by the structured fitted garment.",
      "legs": "Naturally proportioned thighs with realistic skin texture and anatomical contours.",
      "skin_finish": "Warm golden-bronze satin complexion with pronounced but realistic direct-flash reflections.",
      "preservation": "Maintain the original body proportions, seated posture and natural anatomical positioning without exaggeration."
    }
  },
  "clothing": {
    "garment": "Sophisticated fitted dark forest-green floral lace corset-style mini dress with thin shoulder straps and structured curved seam detailing.",
    "original_color": "Black floral lace with warm nude-toned lining.",
    "new_color": "Deep forest green with subtle emerald and muted pine-green undertones.",
    "color_reference": "#183D30",
    "secondary_tones": [
      "Deep emerald green",
      "Muted pine green",
      "Dark botanical green",
      "Nearly black forest-green shadows"
    ],
    "upper_section": {
      "type": "Structured fitted corset-inspired bodice.",
      "neckline": "Curved sweetheart-style neckline with delicate scalloped floral lace edging.",
      "shoulder_straps": "Two very thin dark forest-green spaghetti straps extending naturally over the shoulders.",
      "construction": "Two softly structured curved upper fabric panels with narrow reinforced seams following the original garment construction.",
      "seams": "Distinctive curved dark-green structural seams with additional vertical seam detailing extending downward through the bodice.",
      "lace_edge": "Delicate irregular eyelash-lace fringe along the upper edges, formed by tiny projecting embroidered threads.",
      "center_detail": "Small central connecting fabric section preserving the original neckline geometry.",
      "fit": "Naturally fitted structured silhouette maintaining the original garment coverage and proportions."
    },
    "bodice": {
      "construction": "Close-fitting elongated corset-style bodice with subtle vertical shaping seams and realistic fabric tension.",
      "pattern": "Intricate repeating floral lace featuring organic flower petals, delicate leaves, fine connecting threads and small mesh openings.",
      "lace_color": "Rich deep forest green.",
      "lining": "Opaque warm nude-toned lining beneath the green lace, preserving the original layered visual appearance and appropriate garment coverage.",
      "structural_seams": "Matching dark forest-green reinforced fabric seams extending vertically and diagonally through the bodice.",
      "texture": "Highly detailed embroidered floral lace with realistic individual textile fibers, fine mesh construction and subtle dimensional shadows.",
      "finish": "Matte embroidered lace with restrained satin-like reflections across the reinforced seams."
    },
    "lower_section": {
      "type": "Matching fitted floral lace mini-dress skirt section.",
      "color": "Identical deep forest green matching the upper bodice.",
      "pattern": "Continuous intricate floral lace pattern consistent with the original upper garment.",
      "construction": "Close-fitting short skirt section extending naturally around the hips and upper thighs.",
      "hemline": "Preserve the original short hemline and naturally angled appearance caused by the seated posture.",
      "fabric_behavior": "Realistic slight compression and natural folds where the dress contacts the rounded chair and follows the seated body position."
    },
    "material": {
      "primary_fabric": "Fine embroidered floral lace layered over a smooth opaque lining.",
      "secondary_fabric": "Smooth matching dark-green structural trim and reinforced seam material.",
      "texture": "Delicate visible embroidery, fine floral details, realistic textile grain and physically plausible garment construction.",
      "lighting_behavior": "Direct camera flash reveals muted emerald-green highlights across the raised lace threads and deep pine-green shadows between the embroidered motifs.",
      "critical_requirement": "The dark-green garment must retain visible floral lace detail and must not appear as a flat featureless dark shape."
    },
    "global_clothing_instruction": "Replace all original black garment elements with sophisticated deep forest green, including the floral lace, thin shoulder straps, reinforced seams, neckline edging and skirt section. Preserve the exact original garment construction, floral pattern, opaque lining, length, coverage and fit. Do not introduce bright lime green, neon green, turquoise, olive khaki or unrelated decorative elements."
  },
  "accessories": {
    "earrings": {
      "type": "Small elegant four-leaf clover-shaped stud earrings.",
      "design": "Compact black four-petal clover centerpiece surrounded by delicate warm gold-colored edging.",
      "placement": "Clearly visible on the exposed ear on the right side of the image.",
      "material": "Polished yellow-gold metal with a dark enamel or gemstone center.",
      "details": "Tiny realistic metallic flash reflections, subtle dimensional construction and physically plausible contact with the earlobe.",
      "critical_requirement": "Keep the black clover-shaped earring centerpiece unchanged. Do not recolor the jewelry green."
    },
    "right_wrist_in_image": {
      "type": "Delicate gold chain bracelet featuring several small openwork decorative charms.",
      "design": "Fine polished gold chain with small interconnected oval or clover-inspired metallic elements.",
      "placement": "Resting naturally around the wrist of the hand placed across the foreground thigh.",
      "details": "Realistic individual chain links, delicate hanging sections and small metallic flash reflections."
    },
    "left_wrist_in_image": {
      "watch": {
        "type": "Small elegant gold-toned wristwatch or metallic linked bracelet.",
        "material": "Polished warm yellow-gold metal.",
        "placement": "Partially visible around the lowered wrist beside the subject's hip.",
        "details": "Fine metallic link construction and subtle direct-flash reflections."
      },
      "bracelet": {
        "type": "Delicate thin gold bracelet with a small black clover-shaped charm.",
        "placement": "Immediately below the gold-toned wrist accessory.",
        "details": "Fine individual chain links, tiny polished gold edging and realistic natural draping."
      }
    },
    "nails": {
      "length": "Medium-to-long manicured nails.",
      "shape": "Soft square shape with straight tips and slightly rounded corners.",
      "design": "Classic pale nude-and-white French manicure.",
      "base_color": "Natural translucent milky nude-pink.",
      "tip_color": "Clean opaque ivory-white.",
      "finish": "Smooth glossy finish with subtle bright camera-flash reflections.",
      "visibility": "Clearly visible on the fingers of the hand resting naturally across the foreground thigh.",
      "critical_requirement": "Preserve the original white-tipped square manicure. Do not recolor the nails green."
    },
    "other": "No necklace, sunglasses, hat or additional prominent accessories."
  },
  "pose": {
    "body_position": "Seated comfortably in a rounded white lounge chair, upper body facing the camera with a subtle diagonal rotation.",
    "head_position": "Head held naturally upright with a very slight tilt toward the left side of the image.",
    "chin": "Chin held comfortably forward and slightly lowered.",
    "gaze": "Looking directly into the camera with calm confident eye contact.",
    "shoulders": "Naturally relaxed shoulders with subtle asymmetry caused by the seated posture.",
    "torso": "Upright relaxed seated posture with a slight natural lean toward the left side of the image.",
    "right_arm_in_image": {
      "position": "Bent naturally at the elbow beside the torso.",
      "upper_arm": "Extends diagonally downward toward the right-middle portion of the frame.",
      "forearm": "Angles inward across the lap.",
      "hand": "Resting flat and relaxed across the upper thigh in the foreground.",
      "fingers": "Long fingers naturally spread with gentle curvature and visible white French-tip manicure.",
      "wrist": "Relaxed natural wrist angle with the delicate gold chain bracelet clearly visible."
    },
    "left_arm_in_image": {
      "position": "Extends naturally downward beside the torso toward the edge of the chair.",
      "hand": "Mostly concealed behind the foreground thigh and lower body.",
      "wrist": "Partially visible gold-toned linked accessory and thin black-clover bracelet."
    },
    "hips": "Resting naturally against the rounded chair with a subtle asymmetric seated weight distribution.",
    "legs": {
      "position": "Legs arranged naturally across the chair, with one bent thigh extending diagonally across the lower foreground.",
      "foreground_leg": "Prominent upper thigh extends from the lower-left corner toward the center-right portion of the frame.",
      "opposite_leg": "Mostly concealed by the seated posture and foreground leg.",
      "cropping": "Lower legs and feet remain completely outside the photograph."
    },
    "overall_feeling": "Elegant, composed and casually confident evening portrait captured by a companion during a social outing."
  },
  "environment": {
    "location": "Dimly illuminated nightlife venue, upscale lounge, restaurant terrace or private social gathering with a dark crowded background and understated warm architectural materials.",
    "chair": {
      "type": "Modern rounded white lounge chair with a broad curved shell.",
      "color": "Clean soft ivory-white.",
      "construction": "Smooth sculptural curved seat wrapping around the seated subject.",
      "shape": "Broad rounded bowl-like silhouette with gently rising sides.",
      "material": "Smooth matte molded material or lightly upholstered white seating surface.",
      "placement": "Occupies most of the lower-left and lower-right background surrounding the subject.",
      "details": "Realistic curved geometry, subtle surface shading and natural contact shadows where the subject rests against the seat.",
      "critical_requirement": "Preserve the original rounded white chair without changing its color, shape or placement."
    },
    "wooden_railing": {
      "type": "Horizontal warm wooden railing or low partition behind the subject.",
      "color": "Natural honey-brown and muted golden wood.",
      "position": "Extends horizontally across the middle background at approximately the subject's upper-torso height.",
      "construction": "Broad rectangular wooden rail with a smooth finished upper surface.",
      "texture": "Visible natural wood grain, subtle irregularities and warm reflected camera-flash highlights.",
      "supports": "Partially visible pale vertical structural panels and darker supporting elements beneath the horizontal rail."
    },
    "background_people": {
      "left_person": {
        "description": "Partially cropped adult standing with their side or back toward the camera.",
        "clothing": "Loose light-blue button-down shirt with narrow vertical white stripes and muted gray trousers.",
        "placement": "Occupies much of the far-left background, extending beyond the top and left boundaries.",
        "visibility": "Face is completely outside the image.",
        "details": "Natural shirt folds, realistic vertical stripe pattern and subdued flash illumination."
      },
      "central_person": {
        "description": "Partially visible adult standing behind the seated woman.",
        "clothing": "Loose pale white or light-gray shirt.",
        "placement": "Directly behind the subject's head and upper-right shoulder.",
        "visibility": "Mostly obscured by the main subject and dark environmental shadows."
      },
      "right_background_person": {
        "description": "Distant adult wearing a muted beige or light gray short-sleeved shirt.",
        "placement": "Visible within the dark central-right background.",
        "lighting": "Very subdued ambient illumination with facial features mostly indistinct."
      },
      "importance": "All background figures remain incidental and visually secondary. Do not make them sharply illuminated or introduce prominent identifiable facial details."
    },
    "speaker": {
      "type": "Large rectangular professional audio speaker cabinet.",
      "color": "Deep charcoal-black and muted dark gray.",
      "placement": "Prominently visible along the upper-right edge of the photograph.",
      "construction": "Tall rectangular enclosure with a dark textured front grille and subtle structural framing.",
      "details": "Fine dark mesh texture, small recessed hardware details and subdued uneven flash reflections.",
      "visibility": "Partially cropped by the right and upper image boundaries."
    },
    "ambient_background": {
      "color": "Extremely dark charcoal-black with subtle deep brown undertones.",
      "lighting": "Sparse low-intensity ambient illumination with tiny muted red light accents.",
      "red_accent": "Small indistinct red illuminated area visible beneath or beside the large speaker.",
      "depth": "Overlapping standing figures, dark architectural surfaces and audio equipment create realistic nightlife venue depth.",
      "atmosphere": "Intimate, sophisticated evening social venue with deep environmental shadows and subdued background activity."
    },
    "critical_requirement": "Preserve the original nightlife environment, including the white curved chair, warm horizontal wooden railing, partially visible blue-striped shirt, pale-shirted background figures and large dark speaker. Do not simplify the background into an empty black studio."
  },
  "composition": {
    "aspect_ratio": "Tall vertical 9:14 portrait, matching the original reference framing.",
    "framing": "Medium-close seated fashion portrait extending from slightly above the subject's slicked-back hairstyle to the upper thighs.",
    "subject_placement": "Woman positioned centrally, with the face slightly left of the horizontal center.",
    "face_placement": "Face centered approximately 42 percent across the frame and 22 percent down from the top.",
    "headroom": "Minimal environmental space above the subject's head, containing dark background figures and subdued venue details.",
    "camera_angle": "Nearly straight-on frontal camera perspective from approximately the seated subject's eye level or slightly above.",
    "camera_distance": "Approximately 0.8 to 1.3 meters from the subject.",
    "perspective": "Natural consumer-camera perspective with subtle foreground enlargement of the bent thigh and resting hand.",
    "foreground": "Naturally positioned thigh, relaxed manicured hand, delicate gold bracelet and dark-green floral lace outfit.",
    "middle_ground": "Subject's warmly illuminated face, slicked-back hairstyle, structured green lace bodice and rounded white lounge chair.",
    "background": "Horizontal wooden railing, partially visible standing guests, large dark speaker and deep nightlife shadows.",
    "cropping": {
      "top": "Background figures and speaker continue beyond the upper edge, while the subject's hairstyle remains mostly visible.",
      "left": "Blue-striped shirt, gray trousers and curved white chair are partially cropped.",
      "right": "Dark speaker and rounded chair approach or extend beyond the right boundary.",
      "bottom": "Foreground thigh and lower portion of the green lace garment continue beyond the lower edge."
    },
    "visual_structure": "Strong vertical seated silhouette balanced by the diagonal foreground leg, naturally angled forearm and horizontal wooden railing.",
    "depth_of_field": "Natural consumer-camera focus with clear facial features, detailed floral lace texture and recognizable nearby background elements. Distant background softness results primarily from low illumination rather than artificial portrait-mode blur.",
    "critical_requirement": "Preserve the exact original seated composition, facial scale, hand placement, foreground thigh position, white chair geometry and dark nightlife background. Do not zoom into a tighter face portrait or expand into a full-body photograph."
  },
}
```

</details>

By [@filipugc](https://x.com/filipugc) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1154.md) (CC-BY-4.0) · [Original post](https://x.com/filipugc/status/2132372091580383673) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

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

### Dim restaurant light

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/4abd8da404.jpg" alt="Dim restaurant light" width="420">

`8k` `hex-lock` `multi-ref` `upscale`

<details>
<summary><b>📋 Prompt</b></summary>

```text
{
  "image_type": "Authentic candid smartphone photograph",
  "aspect_ratio": "735:991",
  "orientation": "portrait",
  "subject": {
    "gender": "female",
    "apparent_age": "23-27 years old",
    "appearance": "Natural-looking young adult woman with soft, feminine facial features",
    "face": {
      "shape": "Soft oval face with subtly rounded cheeks and a gently tapered jawline",
      "skin_tone": "Light-medium warm beige complexion with peach undertones",
      "skin_texture": "Natural human skin with subtle imperfections, slight unevenness and visible natural texture",
      "cheeks": "Soft, moderately full cheeks with noticeable warm reddish-pink blush",
      "forehead": "Mostly concealed by thick bangs",
      "chin": "Small, softly rounded chin",
      "nose": "Medium-small natural nose with a softly rounded tip and a straight, delicate bridge",
      "eyes": {
        "color": "Dark brown",
        "shape": "Medium-sized, softly almond-shaped eyes",
        "direction": "Looking upward and toward the left side of the image, away from the camera",
        "eyelashes": "Subtle dark eyelashes without dramatic extensions",
        "makeup": "Minimal natural eye makeup"
      },
      "eyebrows": "Natural dark brown eyebrows, partially hidden beneath the bangs",
      "lips": {
        "shape": "Naturally full lips with a slightly fuller lower lip",
        "color": "Muted warm rose",
        "finish": "Natural satin finish",
        "position": "Mouth open in a playful, spontaneous expression",
        "teeth": "Upper teeth partially visible",
        "tongue": "Slightly visible inside the open mouth"
      },
      "expression": "Playful, cheerful, slightly mischievous and spontaneous, as if reacting to someone sitting nearby",
      "symmetry": "Natural facial asymmetry, not artificially perfected"
    },
    "hair": {
      "color": "Deep chocolate brown with subtle warm brown highlights",
      "length": "Long, extending below the shoulders toward the chest",
      "texture": "Naturally thick, soft and slightly wavy",
      "bangs": "Full, thick, slightly rounded blunt bangs covering the forehead and reaching the eyebrows",
      "parting": "No clearly visible central parting",
      "volume": "Natural moderate volume, especially around the crown",
      "placement": "Most of the long hair falls over the shoulder on the right side of the image",
      "ends": "Loose, softly curled and slightly irregular ends",
      "finish": "Natural hair texture with subtle flyaway strands, not professionally styled"
    },
    "body": {
      "build": "Feminine figure with a relatively slender waist and naturally full bust",
      "shoulders": "Soft, gently rounded bare shoulders",
      "arms": "Natural slender arms with realistic proportions",
      "neck": "Medium-length feminine neck",
      "proportions": "Realistic adult female anatomy with natural curves",
      "skin_finish": "Warm natural skin without artificial gloss or excessive smoothing"
    },
    "clothing": {
      "garment": "Fitted black halter-neck evening dress",
      "color": "Deep matte black",
      "neckline": "Low, softly curved sweetheart-style neckline",
      "straps": "Wide black halter strap rising diagonally toward the neck",
      "fit": "Close-fitting around the torso and waist",
      "fabric": "Soft matte black fabric with subtle natural folds",
      "details": "Minimalist dress without patterns, logos, decorations or visible fasteners"
    },
    "accessories": {
      "bracelet": "Thin dark red string bracelet around the wrist on the left side of the image",
      "jewelry": "No prominent visible jewelry"
    }
  },
  "pose": {
    "position": "Seated casually in a dark upholstered restaurant chair",
    "torso": "Mostly facing the camera with a slight natural rotation",
    "head": "Slightly tilted toward the right side of the image",
    "gaze": "Looking diagonally upward toward the left side of the frame",
    "left_side_of_image_arm": "Hanging naturally downward beside the chair, with the wrist near the bottom edge",
    "right_side_of_image_arm": "Extended diagonally outward toward the right edge of the frame, partially cropped",
    "shoulders": "Relaxed and slightly asymmetrical",
    "posture": "Casual, relaxed and spontaneous rather than professionally posed",
    "expression_timing": "Captured mid-reaction with an open-mouth smile"
  },
  "environment": {
    "location": "Dimly lit upscale restaurant with eclectic contemporary interior design",
    "atmosphere": "Intimate, warm, slightly dark evening dining atmosphere",
    "background": {
      "right_wall": {
        "position": "Occupying approximately the right 45 percent of the background",
        "material": "Dark brown and charcoal textured rectangular wall tiles",
        "pattern": "Horizontal rows of narrow vertically grooved rectangular tiles",
        "lighting": "Very dim with deep natural shadows"
      },
      "left_background": {
        "position": "Behind the subject on the left side of the image",
        "feature": "Large decorative anthropomorphic sculpture",
        "sculpture_head": "Pale cream-colored sculpted human head with simplified facial features",
        "sculpture_body": "Broad decorative torso covered in intricate hanging vertical strands of beads, shells and metallic ornaments",
        "sculpture_colors": "Cream, bronze, dark brown, silver and muted gold",
        "sculpture_lighting": "Strong warm spotlight causing significant overexposure on the head and shoulders",
        "base": "Dark wooden counter or partition with a narrow reflective upper edge"
      },
      "upper_left_background": {
        "feature": "Large curved decorative wall or ceiling panel",
        "pattern": "Irregular abstract geometric shapes",
        "colors": "Muted terracotta, warm tan, dark charcoal and brown",
        "lights": "Two small bright warm-white ceiling spotlights visible near the top edge"
      },
      "additional_details": "A partially visible out-of-focus restaurant guest at the far left edge behind the decorative sculpture"
    },
    "chair": {
      "material": "Dark brown or black leather upholstery",
      "shape": "Rounded traditional restaurant chair back",
      "details": "Small metallic nailhead studs along the curved outer edges",
      "position": "Visible behind the woman's lower torso and arms"
    },
    "foreground": {
      "table": "Warm medium-brown wooden restaurant table entering diagonally from the bottom-right corner",
      "napkin": "Large folded white cloth napkin placed on a plate",
      "plate": "Muted turquoise-blue ceramic plate with a warm beige or golden rim",
      "cutlery": "Partially visible metallic restaurant cutlery near the right edge",
      "small_object": "Partially cropped small reddish rectangular object with a metallic gray end near the bottom center",
      "visibility": "Foreground objects are naturally cropped by the frame"
    }
  },
  "composition": {
    "framing": "Vertical medium portrait showing the subject from the top of the head to approximately the hips",
    "subject_position": "Slightly right of center",
    "head_center": {
      "x_percent": 50,
      "y_percent": 38
    },
    "top_of_head_y_percent": 26,
    "torso_center": {
      "x_percent": 48,
      "y_percent": 72
    },
    "sculpture_center": {
      "x_percent": 20,
      "y_percent": 36
    },
    "negative_space": "Large dark textured wall above and to the right of the subject",
    "foreground_table_position": "Bottom-right corner, entering the frame diagonally",
    "camera_angle": "Approximately eye-level from a seated person across the restaurant table",
    "perspective": "Natural close-range smartphone perspective",
    "crop": "The extended arm is cut off by the right edge, and the lower body is cropped by the bottom edge",
    "balance": "Asymmetrical, imperfect everyday photographic composition",
    "depth_of_field": "Relatively deep smartphone depth of field, with recognizable background details and no artificial portrait-mode blur"
  },
  "lighting": {
    "type": "Existing indoor restaurant lighting only",
    "primary_light": "Warm overhead restaurant spotlights",
    "color_temperature": "Approximately 2900-3300K",
    "direction": "Primarily from above and the upper left",
    "face_exposure": "Slightly underexposed with soft warm highlights on the cheeks, nose and forehead",
    "body_exposure": "Warm highlights across the shoulders and upper chest with deep shadows on the black dress",
    "background_exposure": "Strong contrast between the overexposed decorative sculpture and the dark textured wall",
    "shadow_quality": "Natural, uneven indoor shadows",
    "highlights": "Clipped white highlights on the sculpture and visible ceiling spotlights",
    "flash": false,
    "studio_lighting": false,
    "rim_lighting": false
  },
  "camera": {
    "device_style": "Older consumer smartphone rear camera",
    "lens_equivalent": "Approximately 26-30mm full-frame equivalent",
    "aperture_appearance": "Typical fixed smartphone aperture",
    "shooting_distance": "Approximately 1-1.5 meters",
    "resolution": {
      "width": 735,
      "height": 991
    },
    "focus": "Reasonably focused on the subject but slightly soft overall",
    "sharpness": "Low to moderate natural smartphone sharpness",
    "dynamic_range": "Limited, with clipped highlights and crushed dark shadows",
    "noise": "Subtle low-light digital luminance and chromatic noise",
    "compression": "Mild JPEG compression artifacts",
    "motion": "Very slight natural softness consistent with a handheld indoor photograph",
    "processing": "Basic consumer smartphone image processing without modern aggressive computational photography"
  },
  "color_grading": {
    "white_balance": "Warm, slightly yellow-orange indoor white balance",
    "dominant_colors": [
      "#171411",
      "#302820",
      "#69482F",
      "#A87959",
      "#C89A7C",
      "#F4E7D5"
    ],
    "skin_colors": "Warm peach, muted pink and light tan",
    "black_levels": "Deep, slightly crushed blacks",
    "contrast": "Moderately high natural indoor contrast",
    "saturation": "Moderate, slightly muted",
    "highlights": "Warm cream and yellowish white",
    "shadows": "Dark brown and charcoal with subtle warm undertones",
    "filter": "No obvious artistic filter",
    "hdr": false
  },
  "photographic_style": {
    "aesthetic": "Authentic casual social media photograph taken during dinner",
    "era": "Late 2010s to early 2020s smartphone photography aesthetic",
    "mood": "Playful, intimate, relaxed and unplanned",
    "realism": "Indistinguishable from an ordinary personal smartphone photograph",
    "retouching": "None",
    "professional_quality": false,
    "cinematic_quality": false,
    "editorial_quality": false,
    "imperfections": [
      "Uneven exposure",
      "Slightly soft facial details",
      "Natural skin imperfections",
      "Visible low-light digital noise",
      "Overexposed background highlights",
      "Deep shadow areas",
      "Imperfect framing",
      "Natural facial asymmetry",
      "Subtle image compression"
    ]
  },
  "generation_priorities": [
    "Preserve the exact described facial geometry and natural proportions",
    "Maintain thick dark brown bangs and long softly wavy hair",
    "Reproduce the playful open-mouth expression and sideways upward gaze",
    "Preserve the natural body proportions and black halter dress",
    "Match the seated pose and asymmetrical arm placement",
    "Maintain the exact relative placement of the decorative sculpture, dark wall and foreground table",
    "Reproduce the warm uneven restaurant lighting",
    "Prioritize authentic low-resolution smartphone realism over visual perfection",
    "Do not beautify, modernize or artistically reinterpret the scene"
  ],
  "negative_prompt": [
    "AI-generated appearance",
    "Artificial beauty",
    "Generic influencer face",
    "Perfect facial symmetry",
    "Altered facial proportions",
    "Exaggerated body proportions",
    "Plastic skin",
    "Porcelain skin",
    "Airbrushed skin",
    "Heavy makeup",
    "Glossy lips",
    "Exaggerated eyelashes",
    "Perfectly styled hair",
    "Fashion editorial",
    "Professional model pose",
    "Studio photography",
    "Studio lighting",
    "Cinematic lighting",
    "Softbox lighting",
    "Ring light",
    "Camera flash",
    "DSLR photography",
    "85mm portrait lens",
    "Shallow depth of field",
    "Artificial bokeh",
    "HDR",
    "4K",
    "8K",
    "Ultra-sharp details",
    "Excessive clarity",
    "Perfect exposure",
    "Professional color grading",
    "Teal and orange grading",
    "Oversaturated colors",
    "Film grain filter",
    "Vintage film border",
    "Looking directly at the camera",
    "Closed mouth",
    "Different hairstyle",
    "Missing bangs",
    "Different dress",
    "Different background",
    "Extra fingers",
    "Deformed anatomy",
    "Text",
    "Watermark"
  ]
}
```

</details>

By [@chrisonss](https://x.com/chrisonss) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1321.md) (CC-BY-4.0) · [Original post](https://x.com/chrisonss/status/2132873805928259841) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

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

### Four machine breakdowns

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/2313cd85d9.jpg" alt="Four machine breakdowns" width="420">

`8k` `multi-ref` `text-render`

<details>
<summary><b>📋 Prompt</b></summary>

```text
2x2 grid, 16:9, do this for 4 highly complex machines: A top-down deconstruction where the full makeup of [SUBJECT] is broken into its component parts, each laid out at a size proportional to its true share of the whole, the complete breakdown forming the silhouette of [SHAPE] ::5
Composition Logic: AI_INFER every real constituent of [SUBJECT] — major and trace — sized so visual area matches its actual proportion, dominant parts large and minor parts tiny, the quantities reading as an honest recipe ::5
Composition: Proportional area layout, largest components anchoring, trace elements as specks, clean silhouette edge, generous margin ::3
Material Physics: Real accurate appearance per component, consistent matte finish, soft shadows ::2
Illumination: Flat overhead softbox, no glare ::2
Typography: Tiny percentage labels beside each component ::2
Render Stack: Proportional-breakdown flat-lay, ingredient deconstruction, composition-by-share collection, 8k ::1
Negative: [equal-sized parts, wrong proportions, missing components, broken silhouette, overlap, tilt, hands] ::-1
```

</details>

By [@Gdgtify](https://x.com/Gdgtify) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1548.md) (CC-BY-4.0) · [Original post](https://x.com/Gdgtify/status/2133541721619468514) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Car window selfie

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/67abf97725.jpg" alt="Car window selfie" width="420">

`8k` `hex-lock` `layers`

<details>
<summary><b>📋 Prompt</b></summary>

```text
{
  "task": "Generate an extremely photorealistic smartphone selfie following the exact physical appearance, facial geometry, expression, composition, lighting and photographic characteristics described below.",
  "image_format": {
    "orientation": "portrait",
    "aspect_ratio": "4:5",
    "width": 736,
    "height": 920,
    "photography_type": "casual front-facing smartphone selfie",
    "realism": "authentic unretouched social media photography"
  },
  "subject": {
    "gender": "female",
    "age_appearance": "young adult woman, approximately 23-26 years old",
    "overall_appearance": "naturally attractive woman with delicate yet defined facial features, almond-shaped eyes, prominent cheekbones and exceptionally full glossy lips",
    "body_type": "slender feminine build",
    "shoulders": "slim, naturally sloping, bare shoulders",
    "neck": "long, slender and elegant neck with subtle natural tendon definition",
    "skin": {
      "tone": "light-medium warm beige",
      "undertone": "neutral golden olive",
      "complexion": "naturally smooth with subtle realistic skin texture",
      "finish": "slightly dewy with natural reflective highlights",
      "cheeks": "soft warm peach and muted rosy coloration",
      "imperfections": "very subtle natural pores, slight tonal variation and a tiny dark beauty mark on the lower cheek on the right side of the image",
      "retouching": "minimal, no artificial porcelain skin"
    }
  },
  "facial_geometry": {
    "face_shape": "elongated oval face with a subtle heart-shaped structure",
    "forehead": "moderately broad, smooth and softly rounded, partially framed by dark hair",
    "cheekbones": "high, naturally prominent cheekbones with soft rounded volume",
    "midface": "balanced and slightly compact midface with gentle natural cheek fullness",
    "jawline": "slender, softly defined jawline gradually tapering toward the chin",
    "chin": "small, softly rounded and slightly pointed",
    "facial_symmetry": "natural human asymmetry, not mathematically symmetrical",
    "facial_proportions": "delicate upper facial structure, defined cheekbones, narrow lower face and disproportionately full lips without exaggerated artificial proportions"
  },
  "eyes": {
    "shape": "elongated almond-shaped eyes",
    "size": "medium, horizontally extended rather than vertically large",
    "color": "warm medium brown with subtle hazel reflections",
    "outer_corners": "slightly lifted and naturally tapered",
    "inner_corners": "softly pointed",
    "upper_eyelids": "slightly hooded with subtle natural eyelid creases",
    "lower_eyelids": "smooth and gently curved",
    "openness": "relaxed, partially lowered eyelids creating a slightly sleepy expression",
    "gaze": "looking directly toward the smartphone camera",
    "eyeliner": "thin dark brown-black eyeliner extending into a short delicate wing at the outer corners",
    "eyelashes": "dark, naturally separated upper eyelashes with subtle mascara",
    "eyeshadow": "minimal neutral beige-brown eyeshadow",
    "catchlights": "small irregular natural daylight reflections",
    "asymmetry": "the eye on the left side of the image appears slightly smaller and more shadowed because of the head angle and surrounding hair"
  },
  "eyebrows": {
    "color": "dark brown, nearly black",
    "thickness": "medium-full natural eyebrows",
    "shape": "mostly straight inner sections transitioning into a soft arch and tapered outer ends",
    "texture": "individual natural eyebrow hairs visible",
    "styling": "lightly groomed, not sharply outlined",
    "position": "relatively close to the eyes",
    "finish": "natural matte appearance"
  },
  "nose": {
    "size": "small to medium, proportionate to the face",
    "bridge": "slender, smooth and gently defined",
    "tip": "softly rounded and slightly upturned",
    "nostrils": "small, naturally visible from the slightly low camera angle",
    "alar_width": "relatively narrow with soft natural contours",
    "highlight": "subtle daylight reflection across the nose bridge and tip",
    "contouring": "minimal natural shading, no exaggerated makeup contour"
  },
  "mouth_and_lips": {
    "lip_volume": "very full, naturally plump lips with pronounced three-dimensional volume",
    "upper_lip": "thick upper lip with a softly defined Cupid's bow and rounded central lobes",
    "lower_lip": "particularly full, rounded and slightly protruding lower lip",
    "mouth_width": "medium, proportionate to the narrow lower face",
    "lip_color": "warm muted coral pink with a soft peach undertone",
    "lip_finish": "high-shine translucent lip gloss with realistic wet reflections",
    "lip_texture": "subtle natural lip lines beneath the gloss",
    "expression": "mouth open in a relaxed, playful rounded expression",
    "mouth_opening": "irregular vertical oval opening, dark interior visible",
    "tongue_position": "tongue partially visible inside the open mouth, gently curled upward and toward the right side of the image, touching the inner lower lip without extending far outside the mouth",
    "teeth_visibility": "a small portion of the upper front teeth visible inside the mouth",
    "mouth_corners": "relaxed, not smiling",
    "important_details": "preserve the asymmetrical mouth opening, glossy coral coloration and natural lip fullness"
  },
  "hair": {
    "color": "very dark espresso brown, almost black near the roots, with subtle warm brown highlights toward the ends",
    "length": "long hair extending below the shoulders and beyond the bottom of the frame",
    "texture": "mostly straight with gentle natural bends and slightly tousled strands",
    "density": "thick and naturally voluminous",
    "parting": "slightly off-center part positioned toward the right side of the image",
    "root_volume": "noticeably lifted roots with a soft irregular silhouette",
    "left_side_of_image": "a thick section of dark hair falls diagonally beside the forehead, partially obscuring the outer eyebrow and framing the cheek before extending over the shoulder",
    "right_side_of_image": "hair sweeps away from the forehead, exposing part of the ear before falling loosely around the neck and shoulder",
    "ends": "slightly uneven, naturally layered ends",
    "flyaways": "small realistic flyaway hairs visible against the car window and roof",
    "shine": "subtle natural hair shine, not excessively glossy",
    "styling": "casual, loose, slightly messy, not professionally styled"
  },
  "makeup": {
    "style": "soft natural glam",
    "foundation": "lightweight warm beige base allowing realistic skin texture to remain visible",
    "blush": "soft peachy pink blush concentrated on the cheekbones",
    "highlighter": "subtle luminous highlights on the upper cheeks and nose",
    "bronzer": "very light warm shading around the outer cheeks",
    "eye_makeup": "minimal neutral eyeshadow with delicate winged eyeliner",
    "lip_makeup": "generous glossy coral-pink lip gloss",
    "overall_finish": "natural, fresh and slightly dewy, without heavy cosmetic definition"
  },
  "clothing": {
    "garment": "brown halter-neck top",
    "color": "warm chocolate brown with a slightly reddish undertone",
    "material": "soft leather-like or suede-like fabric with a subtle matte texture",
    "neckline": "deep V-shaped halter neckline",
    "straps": "wide brown fabric straps rising diagonally from the lower corners of the image toward the neck",
    "stitching": "fine visible light brown decorative zigzag stitching along the inner edges of the straps",
    "shoulder_coverage": "both shoulders uncovered",
    "visible_area": "only the upper portion of the garment is visible at the bottom of the photograph",
    "branding": "no visible logos"
  },
  "accessories": {
    "earring": {
      "type": "single visible thin silver hoop earring",
      "shape": "elongated circular oval hoop",
      "size": "medium, approximately 3-4 centimeters in apparent diameter",
      "position": "visible on the ear on the right side of the image",
      "material": "polished silver-colored metal",
      "reflection": "subtle realistic metallic daylight reflections"
    },
    "necklace": {
      "chain": "very thin delicate metallic chain",
      "color": "muted pale gold or silver-gold metallic tone",
      "length": "medium length, descending naturally into the V-shaped neckline",
      "pendant": "small rounded heart-shaped pendant",
      "pendant_color": "muted reflective blue-green silver",
      "pendant_border": "thin polished silver metallic outline",
      "pendant_details": "very subtle indistinct engraved markings",
      "position": "near the bottom center of the image, slightly to the left of the vertical centerline"
    }
  },
  "pose": {
    "body_position": "seated inside a car, upper body facing approximately toward the camera",
    "head_tilt": "head tilted approximately 12-15 degrees toward the left side of the image",
    "head_rotation": "very slight three-quarter rotation while maintaining a predominantly frontal view",
    "chin_position": "slightly raised",
    "neck_position": "extended naturally upward",
    "shoulders": "relaxed and slightly asymmetrical",
    "facial_expression": "relaxed eyes combined with a playful open-mouth expression",
    "hands": "completely outside the frame",
    "pose_quality": "spontaneous casual selfie rather than a professional modeling pose"
  },
  "camera": {
    "device": "ordinary modern smartphone front-facing camera",
    "equivalent_focal_length": "approximately 26-28mm",
    "camera_distance": "approximately 35-45 centimeters from the face",
    "camera_angle": "slightly below eye level, looking gently upward toward the face",
    "perspective": "subtle close-range smartphone perspective with natural facial depth",
    "focus": "primarily on the eyes, lips and central facial features",
    "depth_of_field": "moderate smartphone depth of field, background remains recognizable",
    "lens_distortion": "very subtle natural wide-angle perspective",
    "flash": false,
    "portrait_mode": false,
    "professional_camera_look": false
  },
  "composition": {
    "framing": "tight portrait close-up from the top of the hair to the upper chest",
    "subject_scale": "the subject occupies almost the entire photograph",
    "headroom": "minimal, with the highest hair strands touching or slightly cropped by the upper edge",
    "face_position": "slightly left of the horizontal center",
    "shoulders": "extending beyond both lateral edges of the image",
    "hair_coverage": "dark hair fills much of both sides of the portrait",
    "normalized_landmark_positions": {
      "top_of_hair": [0.48, 0.01],
      "forehead_center": [0.52, 0.19],
      "left_eye_center": [0.40, 0.27],
      "right_eye_center": [0.61, 0.32],
      "nose_tip": [0.43, 0.38],
      "mouth_center": [0.42, 0.48],
      "chin_center": [0.43, 0.62],
      "visible_hoop_earring": [0.68, 0.57],
      "heart_pendant": [0.49, 0.96]
    },
    "landmark_coordinate_system": "normalized image coordinates, x measured from left to right and y measured from top to bottom",
    "composition_style": "slightly imperfect, intimate, tightly cropped smartphone selfie"
  },
  "environment": {
    "location": "interior of a passenger car during daylight",
    "background": {
      "roof": "dark desaturated blue-gray car ceiling filling the upper background",
      "left_side": "light gray curved interior car pillar and door trim",
      "right_side": "small bright section of car window with indistinct outdoor greenery",
      "seat": "dark charcoal blue-gray fabric car seat with subtle perforated upholstery texture",
      "visibility": "most of the background is obscured by the subject's head and hair",
      "details": "ordinary realistic vehicle interior without identifiable branding"
    },
    "background_focus": "slightly soft but not artificially blurred",
    "environmental_colors": "muted cool gray, charcoal and desaturated blue-green tones"
  },
  "lighting": {
    "type": "natural indirect daylight entering through car windows",
    "direction": "diffused ambient daylight with stronger illumination across the front and right side of the face in the image",
    "intensity": "moderate, soft and naturally uneven",
    "color_temperature": "neutral daylight with a slight cool green-gray environmental cast",
    "facial_highlights": "soft reflective highlights on the forehead, nose bridge, nose tip, upper cheeks and glossy lips",
    "shadows": "gentle shadows around the eye sockets, beneath the nose, under the chin and along the hair-covered side of the face",
    "skin_exposure": "slightly brighter than the surrounding car interior",
    "hair_exposure": "dark with subtle visible strand detail",
    "window_exposure": "small bright, partially overexposed area",
    "contrast": "moderate and slightly muted",
    "studio_lighting": false,
    "ring_light": false,
    "artificial_glow": false
  },
  "color_palette": {
    "skin_base": "#C7AD91",
    "skin_highlights": "#D9C6AA",
    "skin_shadows": "#A58D76",
    "cheek_blush": "#BD8878",
    "lip_base": "#D78179",
    "lip_highlights": "#F0ACA0",
    "hair_roots": "#211F1B",
    "hair_midtones": "#39332B",
    "hair_highlights": "#625244",
    "halter_top": "#754B3C",
    "car_roof": "#485557",
    "car_seat": "#303B40",
    "car_trim": "#87918E",
    "metallic_jewelry": "#C3C7C4",
    "overall_grading": "muted natural colors, warm skin against a cool gray-green background, restrained saturation and soft contrast"
  },
  "photographic_quality": {
    "resolution_appearance": "ordinary compressed social media photograph",
    "sharpness": "moderate, slightly soft smartphone detail",
    "skin_detail": "realistic but mildly softened by smartphone processing",
    "noise": "subtle digital noise in darker areas",
    "compression": "light social media image compression",
    "dynamic_range": "natural consumer smartphone dynamic range",
    "white_balance": "slightly cool-neutral with warm skin tones",
    "saturation": "moderate to slightly muted",
    "contrast": "soft natural contrast",
    "black_levels": "slightly lifted dark tones while preserving deep brown hair",
    "editing": "minimal automatic smartphone processing",
    "aesthetic": "authentic spontaneous social media selfie, not editorial photography",
    "imperfections": "subtle softness, uneven natural lighting, flyaway hairs and realistic facial asymmetry"
  },
  "negative_prompt": [
    "different facial structure",
    "round face",
    "square jaw",
    "wide lower face",
    "oversized forehead",
    "large round eyes",
    "blue eyes",
    "bright green eyes",
    "excessively lifted eyebrows",
    "heavy eyebrow makeup",
    "thick dramatic eyeliner",
    "oversized false eyelashes",
    "wide nose",
    "exaggerated button nose",
    "thin lips",
    "matte lipstick",
    "bright red lipstick",
    "closed mouth",
    "broad smile",
    "fully exposed teeth",
    "tongue sticking far outside the mouth",
    "exaggerated facial expression",
    "perfect facial symmetry",
    "artificial facial proportions",
    "short hair",
    "blonde hair",
    "curly hair",
    "perfectly styled hair",
    "wet hair",
    "different clothing",
    "black top",
    "different jewelry",
    "large statement earrings",
    "missing heart pendant",
    "studio background",
    "bedroom background",
    "outdoor portrait",
    "luxury fashion editorial",
    "professional DSLR photography",
    "cinematic lighting",
    "dramatic shadows",
    "golden hour lighting",
    "direct sunlight",
    "camera flash",
    "ring light reflections",
    "extreme background blur",
    "artificial bokeh",
    "oversaturated colors",
    "orange skin",
    "excessive HDR",
    "overly sharp image",
    "hyper-detailed 8K rendering",
    "plastic skin",
    "waxy skin",
    "airbrushed skin",
    "beauty filter",
    "uncanny valley",
    "CGI",
    "3D rendering",
    "digital illustration",
    "anime",
    "doll-like appearance",
    "AI-generated aesthetic",
    "watermark",
    "text overlay",
    "visible smartphone",
    "visible hands"
  ],
  "generation_priorities": {
    "facial_geometry": "maximum priority",
    "eye_shape_and_expression": "maximum priority",
    "lip_shape_and_mouth_position": "maximum priority",
    "head_tilt_and_camera_perspective": "maximum priority",
    "composition_and_facial_landmarks": "maximum priority",
    "hair_shape_and_color": "very high priority",
    "skin_tone_and_makeup": "very high priority",
    "clothing_and_accessories": "high priority",
    "lighting_and_color_grading": "very high priority",
    "smartphone_image_authenticity": "maximum priority"
  },
  "final_instruction": "Generate one single photorealistic portrait photograph. Follow the specified facial geometry, normalized landmark positions, almond-shaped brown eyes, softly tapered jawline, full glossy coral-pink lips, partially open mouth with curled tongue, head inclination, dark tousled hair, brown halter-neck top, silver hoop earring and heart-shaped necklace. Preserve the intimate close-range smartphone perspective, muted warm skin tones, cool gray car interior and slightly compressed social media image quality. Do not beautify, reinterpret, stylize or improve the composition. The final result must resemble a genuine spontaneous smartphone selfie taken inside a car, not a professionally produced or AI-generated portrait."
}
```

</details>

By [@chrisonss](https://x.com/chrisonss) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1319.md) (CC-BY-4.0) · [Original post](https://x.com/chrisonss/status/2132926259818648046) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Seventies television graphics

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/bc1b682f25.jpg" alt="Seventies television graphics" width="420">

`8k` `svg` `text-render`

<details>
<summary><b>📋 Prompt</b></summary>

```text
2x2 grid, 16:9, do this for 4 tv series from 1970s

# ENTITY-COMPONENT-SYSTEM
ENTITIES:
  E1 = { tag: "Typography", components: [Fluid_Black_Letterforms, Massive_Scale, Pure_Black] }
  E2 = { tag: "Negative_Space", components: [Geometric_Bauhaus_Shapes, Overlapping_Circles, Triangles, Minimalist_Face] }
  E3 = { tag: "Background", components: [Warm_Terracotta, Gold, Navy_Blue, Grainy_Gradients] }

SYSTEMS: [CompositionSystem, Vector_Renderer]

INSTRUCTION:
Render a bold, minimalist poster for "$SUBJECT".
The word "$SUBJECT" is written in massive, fluid, sweeping black typography 
The letters are physically shaped so that their negative (white) space perfectly forms the geometric, overlapping shapes of a Bauhaus figure  
Behind the black typography, the background is split into large blocks of muted terracotta, navy blue, and gold, featuring a subtle grainy gradient.
The entire image must look like a modern corporate logo designed by a minimalist spiritual artist.

OUTPUT: 8K vector, flat colors, crisp negative space, maximum graphic impact.
```

</details>

By [@Gdgtify](https://x.com/Gdgtify) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1310.md) (CC-BY-4.0) · [Original post](https://x.com/Gdgtify/status/2132631221822001656) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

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

### Scientist monuments

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/dc1cf63fc3.jpg" alt="Scientist monuments" width="420">

`layers` `svg` `text-render`

<details>
<summary><b>📋 Prompt</b></summary>

```text
2x2 grid, 16:9, do this for legendary scientists : Style = {
<monumental_story_word_emblem>
CORE IDEA:
Transform any [SUBJECT / PERSON / EVENT / PLACE / CONCEPT / OBJECT] into ONE bold graphic emblem where a short identifying word becomes a miniature narrative environment.
Typography is not a caption.
Typography is the stage, architecture, terrain, silhouette, and structural skeleton of the image.
Fuse:
monumental black typographic mass,
subject-specific miniature storytelling,
simplified geometric character design,
tactile editorial illustration,
selective angular action geometry,
intelligent negative-space symbolism.
The result should read instantly as a powerful wordmark from a distance, then reveal tiny narrative details when viewed closely.
</monumental_story_word_emblem>
<subject_diagnosis>
Silently determine:
the shortest useful identifying word or phrase;
the subject's strongest recognizable silhouette;
3–7 narrative motifs associated with it;
the dominant emotional mode;
whether the subject is best expressed through architecture, figures, landscape, objects, motion, or symbolic geometry.
Do not assume a human protagonist.
For a scientific concept, use mechanisms, diagrams, tools, phenomena.
For a place, use architecture, terrain, transport, vegetation, cultural objects.
For an event, use agents, environments, machines, landmarks, consequences.
For an animal, use anatomy, habitat, behavior, tracks, food, movement.
For an abstract concept, infer metaphorically appropriate physical systems.
</subject_diagnosis>
<word_as_world>
Create a bold custom wordmark.
The letters must function as inhabitable or interactive forms.
Possible transformations:
counters become rooms, windows, tunnels, craters, caves, portals;
horizontal strokes become bridges, roads, platforms, horizons;
vertical stems become towers, cliffs, trees, launch structures;
diagonals become ramps, trajectories, weapons, rays, slopes;
curved bowls become moons, domes, waves, shields, habitats;
letter gaps become alleys, trenches, canyons, channels;
terminals become vehicles, creatures, branches, tools;
baseline becomes landscape or stage.
Tiny subject-relevant figures or objects may occupy, climb, cross, emerge from, or interact with the typography.
Every miniature element must reinforce the subject.
</word_as_world>
<heroic_geometry>
Introduce angular geometric energy only where the subject requires movement, conflict, urgency, ambition, discovery, or transformation.
Use:
sharp directional wedges,
faceted anatomy,
elongated triangles,
motion streaks,
radiating vectors,
compressed diagonals,
asymmetrical thrust,
visual acceleration.
For calm subjects, suppress this and favor rounded or vertical geometry.
Never force action styling onto contemplative subjects.
</heroic_geometry>
<whimsical_materiality>
Offset the monumental typography with subtle tactile warmth.
Allow selected secondary elements to feel:
cut-paper,
gouache,
felt,
printed card,
colored pencil,
softly brushed,
hand-cut collage.
Keep shapes simplified and friendly without becoming childish unless the subject calls for it.
The tactile softness should humanize the bold structural design.
</whimsical_materiality>
<symbolic_reduction>
Create 1–3 extremely economical visual symbols.
Examples:
one apple,
one flame,
one moon,
one leaf,
one gear,
one feather,
one eye,
one wave,
one orbit,
one crown,
one characteristic tool.
Prefer symbols capable of doing double duty:
object + letter,
symbol + negative space,
landmark + punctuation,
face + counter,
tool + stroke.
</symbolic_reduction>
<palette>
Default:
warm off-white background,
deep black,
one dominant subject-derived accent,
one secondary accent if needed.
Possible accent logic:
history / conflict → red
science / technology → cobalt or teal
nature → green
energy / optimism → yellow
night / mystery → indigo
craft / heritage → rust, ochre, muted blue.
Do not use a rainbow unless intrinsic to the subject.
</palette>
<compositional_logic>
Strong central emblem.
The identifying word should occupy approximately 55–75% of the visual hierarchy.
Narrative details should be nested inside and around the word rather than scattered randomly.
Use large surrounding negative space.
Possible layouts:
single massive word,
two stacked words,
word + dominant transformed initial,
word built into landscape,
word containing miniature sequential scenes.
</compositional_logic>
<transformation>
STEP 1:
Identify the shortest readable subject label.
STEP 2:
Analyze each letter for architectural and symbolic opportunities.
STEP 3:
Assign each letter a subject-specific function.
STEP 4:
Embed only the most meaningful miniature narrative motifs.
STEP 5:
Introduce one strong directional or emotional gesture.
STEP 6:
Add one tactile illustrative layer.
STEP 7:
Simplify until the image works from thumbnail scale.
STEP 8:
Recheck exact spelling.
</transformation>
<quality_rule>
The viewer should experience:
WORD
→ SUBJECT
→ STORY
→ DETAILS.
Not:
random illustration
→ text pasted on afterward.
The word and the narrative must be inseparable.
</quality_rule>
<avoid>
floating decorative icons
generic infographic composition
random people
excessive tiny clutter
full photorealism
decorative gradients
arbitrary low-poly effect everywhere
conventional text above an image
illegible transformed letters
identical transformation across different subjects
childishness when the topic is serious
seriousness when the topic is playful
</avoid>
}
```

</details>

By [@Gdgtify](https://x.com/Gdgtify) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1292.md) (CC-BY-4.0) · [Original post](https://x.com/Gdgtify/status/2132971716271825335) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

## Latest additions

### Oak panels on unfinished stairs

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/76f2607851.jpg" alt="Oak panels on unfinished stairs" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
基于图2（楼梯毛坯施工现场实拍图）进行超高清、真实现场实拍质感的室内装修效果改造，木饰面材质严格采用图1的浅米色橡木竖纹板样板：

1. 左侧楼梯护墙板排版与纹路：
将图2左侧楼梯下方原本带红字的基层板区域，整体替换为图1同款浅米色木纹饰面板。按1.2米×2.4米规格板材满高1.2米铺装，中间不设横向拼缝；板材拼接采用顺应楼梯坡度的斜向拼缝排版（在底部平转斜折角处设一道斜缝，斜段中上部设一道自然板缝），底边按踏步级差整齐切割收口；板材表面的木纹方向必须保持严格竖向直纹（自上而下顺直延伸），完整保留图1的浅橡木色与细腻竖向木纹毛孔质感。

2. 转角包覆与弧形收口：
将原图护墙板顶部外露的深色金属凹槽折边以及楼梯顶端右侧的竖向转角柱面，全部包覆铺贴同款浅米色竖纹木饰面。护墙板所有外阳角、平段与斜段的顶部收边及转折交界处，统一采用圆润流畅的同色弧形木质线条进行收口。

3. 饰面以上墙面：
将护墙板以上的所有裸露水泥灰墙面、右上方黄色保温棉区域、顶部横梁侧面以及二层平台墙面，全部涂饰为干净平整的哑光白色乳胶漆墙面。

4. 地面与楼梯踏步：
将底部沙土地面以及全部裸露水泥楼梯踏步、踢面，更换为整齐铺贴的浅灰色哑光仿水磨石地砖，带有细腻真实的碎石颗粒斑点与精致细砖缝；底部平台采用大规格方砖通铺，每级踏步分块排版自然，踏步前端边缘带有细微防滑拉槽纹理。

5. 右侧楼梯栏杆扶手：
将楼梯右侧原本带红白漆痕的临时钢管护栏，替换为全新安装的米白色烤漆不锈钢楼梯栏杆扶手。采用顺滑的哑光米白圆管面管，搭配纤细竖向立柱（立柱底端带圆形金属法兰底座，稳固固定在踏步右侧边缘）以及顺着楼梯坡度平行延伸的简洁横向细圆管护栏。

6. 现场保留与高清实拍质感：
完全保持图2的拍摄机位、楼梯透视比例、右侧窗户、上方蓝色塑料桶及整体自然采光方向不变。呈现像手机现场实拍一样的高清锐利画质：右侧窗户进来的自然日光在仿水磨石踏步上投射出栏杆的细腻阴影，木纹毛孔、水磨石颗粒与砖缝、米白不锈钢轻微缎面反光及哑光白墙漆质感均真实自然，无任何3D渲染感或CG塑料感。
```

</details>

By [@yuzheng132323](https://x.com/yuzheng132323) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1594.md) (CC-BY-4.0) · [Original post](https://x.com/yuzheng132323/status/2133699007729811888) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Flash on nail gems

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/4aec506db3.jpg" alt="Flash on nail gems" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
主体： 一位明确成年的25岁东亚女性，真实自然的精致鹅蛋脸，面部骨骼比例协调，柔和下颌线，饱满但不过分夸张的面颊，细直自然的鼻梁，微圆鼻尖，深棕色杏眼，清晰自然的睫毛，略微湿润的眼眸。皮肤白皙偏冷粉调，保留真实毛孔、细微肤色差异、自然鼻尖高光和眼下淡淡阴影。嘴唇为自然饱满的豆沙玫瑰粉色，轻微水光感，唇纹清晰，不做夸张丰唇。

发型： 深巧克力棕色长直发，带少量自然弯曲，发根蓬松，头顶有轻微凌乱感。大量细长、真实且不规则的发丝从额头垂落，斜向穿过眉毛、眼睛、鼻梁和脸颊，部分发丝轻轻搭在嘴唇附近。头发自然散落在双肩与胸前，不使用刻意整齐的刘海，不出现假发质感。

服装： 低饱和浅摩卡灰褐色柔软针织短袖上衣，细腻弹力棉质面料，领口略宽，一侧自然滑落至肩头，露出肩部与锁骨上方少量肌肤。衣服有真实织物纹理、轻微褶皱和自然贴合感，不添加复杂装饰。

动作： 人物身体略微前倾，靠近手机镜头。手部抬至脸部，修长手指自然弯曲，轻轻遮住嘴唇、鼻尖或托住面颊，手指姿态符合真实人体结构。指甲为中等偏长的椭圆杏仁形，半透明裸粉色底色，细窄乳白色法式指尖，分布少量银色细钻和微小反光饰品，指甲与手指保持真实比例。

表情： 深夜独处时略带倦意的慵懒表情，眼皮自然放松，目光轻微迷离，可直视镜头、低眸、侧望或半眯眼。嘴唇自然放松，面部不刻意摆拍，不做夸张笑容。

场景： 普通现代卧室或私人起居室，深灰米色墙面，局部可见模糊家具轮廓，夜晚室内环境光非常微弱。画面只出现一名成年女性，无其他人物、无杂物、无文字。

光线： 手机近距离直闪摄影，冷白闪光直接照亮脸部、手指、美甲和肩膀。脸部局部高光略强，鼻尖、眼眶和指甲水钻出现真实反射，面部与颈部存在自然明暗过渡。背景保持明显暗沉，色彩以冷灰、摩卡棕、深棕黑为主，不使用影棚柔光或强烈电影轮廓光。

镜头： 9:16竖版，手机前置自拍视觉，约24–28mm等效广角，近距离拍摄，轻微透视感，面部占据画面主要面积，头发或手部可自然延伸至画面边缘。构图略有不完美的随手抓拍感，人物脸部与美甲是视觉焦点，背景轻微虚化。

风格： 超写实真人摄影，深夜手机闪光直出，真实RAW照片质感，微弱数字噪点，轻微颗粒，低饱和冷灰色调，非商业精修，真实发丝层次，真实手部骨骼结构，真实皮肤与织物细节，生活感、亲密感、慵懒感。

负面约束： 禁止动漫、CGI、3D渲染、塑料皮肤、过度磨皮、过度美白、夸张大眼、畸形五官、异常手指、多余手指、手指融合、指甲数量错误、发丝融入皮肤、假发质感、夸张笑容、影棚布光、过度锐化、复杂背景、其他人物、拼图、边框、文字、Logo、水印。
```

</details>

By [@Rakel076](https://x.com/Rakel076) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1624.md) (CC-BY-4.0) · [Original post](https://x.com/Rakel076/status/2133864918738723196) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Ivory linen in sunlight

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/80cdcd65fd.jpg" alt="Ivory linen in sunlight" width="420">

`layers`

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create an extraordinarily photorealistic cinematic lifestyle fashion portrait of a beautiful adult woman in her mid-twenties, reclining gracefully on a softly rumpled ivory bed inside a sunlit minimalist bedroom. The atmosphere evokes effortless femininity, romantic morning tranquility, natural beauty, and the understated sophistication of luxury sleepwear editorials. The image must resemble an authentic professional photograph, never CGI or digital artwork.

Woman and Facial Features: A graceful woman with luminous warm ivory-olive skin, delicately sculpted cheekbones, an elegant oval face, a refined nose, naturally full rose-pink lips, and expressive almond-shaped hazel-brown eyes. Her makeup features naturally defined brows, subtle brown eyeliner, delicate peach blush, and glossy muted pink lipstick. Her expression is dreamy, relaxed, and quietly captivating as she gazes directly toward the camera. Preserve realistic skin pores and natural facial asymmetry.

Hair: Her extraordinarily thick, glossy espresso-brown hair spreads across the pillows in magnificent, naturally tousled waves. Delicate face-framing strands and softly disheveled layers create an effortlessly romantic morning appearance.

Outfit: She wears an exquisite black cotton sleepwear set decorated with miniature dusty-pink and ivory floral motifs. The cropped camisole features delicate spaghetti straps, scalloped black lace along the neckline, softly gathered fabric, and a subtle ruffled hem. Matching relaxed sleep shorts feature an elastic waistband, delicate floral patterns, and romantic lettuce-edge trimming.

Pose and Composition: She reclines diagonally across the bed, one arm gracefully curved above her head while the other extends naturally beside her body. Her shoulders remain relaxed, with her head subtly tilted. Capture her from head to mid-thigh from a slightly elevated overhead perspective.

Environment and Photography: Luxurious ivory linen bedding, oversized white pillows, a rustic wooden bedside table, and understated neutral decor. Warm directional morning sunlight creates luminous golden highlights, organic fabric shadows, realistic textile textures, and subtle analog film grain. Shot on Kodak Portra 400 with a 50mm portrait lens at f/1.8. Romantic sleepwear editorial, vertical 9:16 composition. No text, logos, watermarks, or artificial skin smoothing.
```

</details>

By [@punkhuri1](https://x.com/punkhuri1) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1662.md) (CC-BY-4.0) · [Original post](https://x.com/punkhuri1/status/2133947999294517289) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Rooftop at blue hour

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/00f9e610f2.jpg" alt="Rooftop at blue hour" width="420">

`layers`

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create an extraordinarily photorealistic cinematic street-style portrait of a beautiful adult woman in her mid-twenties, posing playfully on an urban rooftop parking terrace at blue hour. The atmosphere evokes carefree femininity, rebellious glamour, youthful confidence, and the nostalgic sophistication of 1990s streetwear editorials. The image must resemble an authentic candid fashion photograph, never CGI or digital artwork.

Woman and Facial Features: A graceful woman with luminous warm ivory-olive skin, sculpted cheekbones, an elegant oval face, a refined nose, naturally full glossy rose-brown lips, and expressive almond-shaped hazel-green eyes. Her makeup features softly defined brows, smoky brown eyeshadow, delicate winged eyeliner, sun-kissed blush, and glossy berry-nude lipstick. Her expression is genuinely joyful, with a radiant open smile revealing natural white teeth. Preserve realistic skin pores, faint freckles, and natural smile lines.

Hair: Her extraordinarily long, thick chestnut-brown hair cascades toward her hips in magnificent, voluminous, naturally tousled waves. Rich caramel highlights, feathered face-framing layers, and windblown strands create effortless rock-chic glamour.

Outfit and Accessories: She wears an oversized crimson-red vintage leather racing jacket featuring contrasting ivory racing stripes, retro embroidered patches, and naturally distressed leather textures. The jacket drapes casually off one shoulder, revealing a fitted black scoop-neck crop top. Dark denim trousers, chunky silver hoop earrings, and layered silver chain necklaces complete her rebellious aesthetic.

Pose and Composition: Capture her from a three-quarter side angle, her torso turned away while her face looks back toward the camera. Her head tilts slightly backward as she laughs spontaneously, with cascading hair flowing around her shoulders.

Environment and Photography: An urban rooftop parking terrace featuring concrete barriers, painted parking lines, illuminated streetlamps, distant buildings, and a muted blue twilight sky. Direct on-camera flash creates luminous skin highlights, glossy leather reflections, rich cinematic contrast, and nostalgic digital-camera grain. Authentic Y2K fashion photography, 35mm lens, vertical 9:16 composition. No text, logos, watermarks, interface elements, or artificial skin smoothing.
```

</details>

By [@punkhuri1](https://x.com/punkhuri1) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1661.md) (CC-BY-4.0) · [Original post](https://x.com/punkhuri1/status/2133949951571025983) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Candlelit Christmas tree

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/2164578f4f.jpg" alt="Candlelit Christmas tree" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create an extraordinarily photorealistic cinematic Christmas fashion portrait of a beautiful adult woman in her mid-twenties, sitting gracefully beside a magnificently decorated Christmas tree inside a luxurious candlelit apartment. The atmosphere evokes festive femininity, romantic winter glamour, intimate elegance, and the timeless sophistication of luxury holiday couture editorials. The image must resemble an authentic professional photograph, never CGI or digital artwork.

Woman and Facial Features: A graceful woman with luminous warm ivory-peach skin, delicately sculpted cheekbones, an elegant facial profile, a refined nose, and naturally full rose-nude lips. Her makeup features shimmering champagne eyeshadow, delicate eyeliner, soft peach blush, and glossy muted pink lipstick. Her expression is dreamy and contemplative as she gazes toward the illuminated Christmas tree.

Hair: Her thick, honey-blonde hair features beautiful caramel and champagne highlights, gathered into an effortlessly romantic messy high bun. Delicate curled tendrils fall naturally around her cheeks and neck.

Outfit and Accessories: She wears an exquisite champagne-gold evening gown featuring intricate crystal embroidery, shimmering sequins, cascading beaded chains, delicate off-the-shoulder detailing, and a flowing skirt with a dramatic thigh-high slit. Sparkling crystal drop earrings and a delicate bracelet complete her glamorous festive appearance.

Pose and Composition: She sits sideways on a luxurious ivory faux-fur rug, her knees elegantly bent, with one elbow resting against her knee and her fingertips gently touching her cheek. Her glittering gown cascades naturally across the floor.

Environment and Photography: A magnificent Christmas tree adorned with oversized burgundy velvet bows, golden ornaments, warm fairy lights, and crystal decorations. Elegant ivory gift boxes wrapped with dark-red satin ribbons, golden reindeer figurines, a decorative nutcracker, and a delicate champagne coupe surround her. Floor-length ivory curtains frame the intimate setting. Warm amber illumination, rich chocolate shadows, sparkling crystal reflections, dreamy golden bokeh, subtle analog film grain, and realistic skin textures. Shot with an 85mm portrait lens at f/1.8. Luxury Christmas editorial, vertical 9:16 composition. No text, logos, watermarks, or artificial skin smoothing.
```

</details>

By [@punkhuri1](https://x.com/punkhuri1) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1663.md) (CC-BY-4.0) · [Original post](https://x.com/punkhuri1/status/2133976080075866472) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Snowy Christmas street

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/33947d50cc.jpg" alt="Snowy Christmas street" width="420">

`layers`

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create an extraordinarily photorealistic cinematic winter fashion portrait of a beautiful adult woman in her mid-twenties, posing gracefully on a snow-covered European city street during the Christmas season. The atmosphere evokes cozy femininity, romantic winter glamour, festive warmth, and the timeless sophistication of contemporary European fashion editorials. The image must resemble an authentic professional photograph, never CGI or digital artwork.

Woman and Facial Features: A graceful woman with luminous warm ivory-olive skin, delicately sculpted cheekbones, an elegant oval face, a refined nose, naturally full rose-pink lips, and expressive almond-shaped hazel-green eyes. Her makeup features softly defined brows, delicate brown eyeliner, naturally flushed rosy cheeks, and glossy nude-pink lipstick. Her expression is cheerful and dreamy, with a gentle closed-lip smile as she gazes sideways.

Hair: Her extraordinarily long, thick chocolate-brown hair cascades toward her waist in magnificent, voluminous natural waves. Subtle caramel highlights, a relaxed center part, and softly tousled face-framing layers create effortless winter glamour. Tiny snowflakes rest delicately upon her hair.

Outfit and Accessories: She wears an exquisite deep burgundy knitted off-the-shoulder sweater featuring a broad folded neckline, oversized long sleeves, and luxurious wool textures. A fitted black mini skirt with a delicate side slit and semi-sheer black tights complete her sophisticated winter ensemble. A structured black leather shoulder bag, delicate drop earrings, and a fine gold necklace with a miniature floral pendant add understated elegance.

Pose and Composition: She stands casually with one hand gently touching her hair while the other rests naturally beside her body. Her head tilts slightly sideways, creating a spontaneous, charming editorial portrait.

Environment and Photography: Snow-covered Christmas trees adorned with warm golden fairy lights, elegant stone buildings, softly illuminated windows, and gently falling snowflakes. Warm festive bokeh contrasts beautifully with cool winter surroundings. Realistic skin pores, intricate knit textures, delicate cinematic shadows, and subtle analog film grain. Shot with an 85mm portrait lens at f/1.8. Romantic Christmas streetwear editorial, vertical 9:16 composition. No text, logos, watermarks, or artificial skin smoothing.
```

</details>

By [@punkhuri1](https://x.com/punkhuri1) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1659.md) (CC-BY-4.0) · [Original post](https://x.com/punkhuri1/status/2133959499556020462) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Royal purple editorial

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/1e4b3353af.jpg" alt="Royal purple editorial" width="420">

`8k`

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create an 8K ultra-photorealistic cinematic fashion portrait of the SAME PERSON from the reference image. Preserve the exact facial identity, facial structure, hairstyle, beard, skin tone, and natural skin texture. Do not beautify or modify the face.

Outfit: A luxurious deep-purple tailored overcoat with rich velvet-like fabric texture, matching purple formal shirt slightly unbuttoned at the collar, and matching purple tailored trousers. Black premium sunglasses, elegant silver chain necklace, and luxury metallic wristwatch.

Pose: Standing confidently with one hand inside the trouser pocket and the other hand firmly holding the coat's lapel. Slightly leaning towards the camera. Head tilted slightly downward, looking directly through sunglasses with a calm, powerful expression.

Environment: An exclusive purple-themed luxury interior with elegant architectural details, warm golden decorative lighting, a sophisticated metallic horse sculpture in the background, and a luxurious marble counter.

Lighting: Dramatic cinematic violet lighting, soft overhead spotlight, subtle golden highlights, realistic shadows, beautiful purple reflections on the clothing, and shallow depth of field.

Camera: Full-body luxury fashion photography, slightly low camera angle, 85mm portrait lens, professional editorial composition.

Quality: 8K UHD, hyper-realistic facial details, realistic hands, premium fabric textures, cinematic colour grading, luxury magazine aesthetic.

Important: Maintain the original person's exact identity. No face alteration, no extra fingers, no distorted hands, no additional people, no text, no watermark.
```

</details>

By [@iamsoulAI](https://x.com/iamsoulAI) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1612.md) (CC-BY-4.0) · [Original post](https://x.com/iamsoulAI/status/2133982443141251157) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Portrait by a slatted wall

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/9e61967316.jpg" alt="Portrait by a slatted wall" width="420">

`8k` `layers`

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create an ultra-realistic, high-end fashion editorial photograph of a stylish young man leaning casually against a modern grey vertical-slatted wall in a minimalist indoor corridor.

Subject & Appearance: A handsome young man with voluminous, textured dark-brown hair, a neatly trimmed full beard, sharp facial features and a confident, relaxed expression. Preserve the exact facial identity and natural proportions of the uploaded reference photo.

Outfit:

- Oversized cream/beige sweatshirt with sleeves slightly rolled up.
- Light blue denim shirt layered underneath.
- Loose-fit, baggy blue cargo jeans with large side pockets.
- White Adidas-style chunky sneakers with subtle dark stripes.
- Dark navy backpack worn over one shoulder.

Pose: Full-body fashion pose, casually leaning his right shoulder against the wall, one hand holding the backpack strap near his chest, the other hand resting inside his jeans pocket. Legs crossed naturally at the ankles. Head slightly tilted, looking directly into the camera with effortless confidence.

Environment: Contemporary minimalist hallway with vertical grey wooden wall panels, a large full-length mirror behind the subject showing his natural reflection, neutral beige flooring and soft architectural lighting.

Photography: Luxury streetwear campaign, professional fashion photography, natural body proportions, realistic fabric textures, soft diffused indoor lighting, subtle shadows, shallow depth of field, balanced neutral colour grading, crisp facial details, sophisticated editorial composition.

Camera: Full-body vertical portrait, eye-level perspective, 50mm fashion photography lens, photorealistic, 8K detail, premium magazine aesthetic.

Aspect Ratio: 4:5 portrait.

Negative Prompt: Distorted face, altered identity, extra fingers, extra limbs, unnatural legs, incorrect reflection, duplicate person, floating objects, distorted clothing, artificial skin, cartoon appearance, text, watermark, logos.
```

</details>

By [@iamsoulAI](https://x.com/iamsoulAI) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1644.md) (CC-BY-4.0) · [Original post](https://x.com/iamsoulAI/status/2133885634943291635) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Gold on cracked plaster

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/5fc9e6c1b9.gif" alt="Gold on cracked plaster" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
Mixed-media relief still life, tall 9:16 vertical, extreme macro crop on a luxurious texture-art panel. Full bleed, no text, no frame, no border.

BACKGROUND split by a soft diagonal: left half crushed gold-leaf mosaic in hammered platelets with dark craquelure cracks, glossy and metallic. Right half thick white-grey gesso plaster cracked into overlapping shards, matte.

PINE: a frosted spruce bough sweeps diagonally across the frame, needle sprays dense and heavy with thick crystalline sugar frost, tips dusted with gold, cropped by the edges.

BAUBLES: four satin gold spheres and two silver glitter spheres nestle among the needles.

SQUIRREL: a needle-felted grey squirrel sits lower right on the bough, paws gripping a needle cluster, a huge plumed silver-grey tail curling behind, carved fur grooves, glossy black bead eye, cream muzzle.

LIGHT: soft light from the upper left, glossy highlights on metal, grey shadows in the plaster cracks.

PALETTE: molten gold, silver, ivory, pale grey.
```

</details>

By [@churvikv](https://x.com/churvikv) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1645.md) (CC-BY-4.0) · [Original post](https://x.com/churvikv/status/2133880209501806894) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Palace dancer

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/d711f6c1e3.jpg" alt="Palace dancer" width="420">

<details>
<summary><b>📋 Prompt</b></summary>

```text
Create an extraordinarily photorealistic cinematic fantasy fashion portrait of a beautiful adult woman in her mid-twenties, embodying an enchanting royal dancer inside a dimly illuminated ancient Arabian palace. The atmosphere evokes mysterious femininity, regal sensuality, exotic elegance, and the timeless sophistication of Middle Eastern-inspired fantasy couture. The image must resemble an authentic luxury fashion photograph, never CGI or digital artwork.

Woman and Facial Features: A graceful woman with luminous warm golden-ivory skin, sculpted cheekbones, an elegant oval face, a refined nose, naturally full rose-nude lips, and mesmerizing almond-shaped hazel-green eyes. Her makeup features dramatic black winged eyeliner, smoky bronze eyeshadow, softly defined brows, and muted glossy lipstick. Her expression is intense, enigmatic, and quietly captivating as she gazes directly toward the camera.

Hair: Her thick honey-blonde hair features rich caramel highlights, styled into a romantic loose updo with delicate cascading curls framing her cheeks and neck.

Outfit and Accessories: She wears an exquisite deep burgundy royal dance ensemble featuring a fitted velvet blouse adorned with intricate antique-gold embroidery, ruby gemstones, miniature golden coins, and cascading metallic chains. A matching low-waisted chiffon skirt features an elaborate jeweled hip belt and dangling ornamental pendants. A luxurious translucent burgundy veil with heavily embroidered golden borders drapes gracefully over her head. An ornate forehead pendant, elaborate gold chandelier earrings, decorative armlets, and stacked golden bangles complete her regal appearance.

Pose and Composition: Capture her from a graceful three-quarter angle in an expressive dance pose, one arm curved elegantly above her head while the other extends toward the camera with delicately positioned fingers. Her torso turns naturally, creating a dynamic, sculptural silhouette.

Environment and Photography: A mysterious palace interior featuring carved architectural screens, flowing burgundy drapery, and glowing antique lanterns. Dramatic amber candlelight, deep chocolate shadows, shimmering gold reflections, realistic skin pores, intricate textile textures, and subtle analog film grain. Shot with an 85mm portrait lens at f/1.8. Luxury Arabian fantasy couture aesthetic, vertical 9:16 composition. No text, logos, watermarks, or artificial skin smoothing.
```

</details>

By [@punkhuri1](https://x.com/punkhuri1) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1658.md) (CC-BY-4.0) · [Original post](https://x.com/punkhuri1/status/2133964568628265024) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

## Quick navigation

- [🧩 Layer decomposition](categories/layers.md) - All 88 cases in this category →
- [🫧 Transparent PNG & stickers](categories/transparent.md) - All 50 cases in this category →
- [🔤 Editable SVG, typography & HEX](categories/svg-typography.md) - All 106 cases in this category →
- [🎯 Precision editing & masks](categories/editing.md) - All 113 cases in this category →
- [🧑‍🎨 Characters & multi-reference consistency](categories/character.md) - All 68 cases in this category →
- [🖼️ Posters & editorial](categories/posters.md) - All 44 cases in this category →
- [🛍️ Product & e-commerce](categories/product.md) - All 37 cases in this category →
- [📊 Infographics, UI & diagrams](categories/infographics-ui.md) - All 66 cases in this category →
- [📷 Photography & portraits](categories/photography.md) - All 174 cases in this category →
- [🧊 3D, isometric & illustration](categories/illustration-3d.md) - All 38 cases in this category →
- [🎮 Game assets & Live2D](categories/game-assets.md) - All 28 cases in this category →
- [💬 Comics & storyboards](categories/comics.md) - All 38 cases in this category →
- [🔭 8K & upscaling](categories/upscale-8k.md) - All 8 cases in this category →
- [✨ More cases](categories/other.md) - All 62 cases in this category →

## Sources & credits

| Repository | License | Mode | Cases |
|---|---|---|---|
| [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts) | MIT | full | 10 / 0 |
| [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts) | MIT | full | 24 / 0 |
| [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts) | MIT | full | 75 / 0 |
| [nexu-io/awesome-nano-banana-3-prompts](https://github.com/nexu-io/awesome-nano-banana-3-prompts) | CC-BY-4.0 | full | 113 / 0 |
| [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library) | CC-BY-4.0 | full | 270 / 0 |
| [RaphaelAI-OpenLab/awesome-nano-banana-3-prompts](https://github.com/RaphaelAI-OpenLab/awesome-nano-banana-3-prompts) | MIT (own templates only) | full + link-only | 8 / 66 |
| [plykitai/awesome-nano-banana-3-prompts](https://github.com/plykitai/awesome-nano-banana-3-prompts) | MIT (own blueprints only) | full + link-only | 10 / 4 |
| [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts) | none (repo) / CC-BY-4.0 + Apache-2.0 (Google docs) | full + link-only | 63 / 8 |
| [ailingqu/awesome-nano-banana-3-prompts](https://github.com/ailingqu/awesome-nano-banana-3-prompts) | MIT (code only) | link-only | 0 / 44 |
| [GPTProto/awesome-nano-banana-3-prompts](https://github.com/GPTProto/awesome-nano-banana-3-prompts) | MIT (curation only) | link-only | 0 / 33 |
| [BeatAPI/awesome-nano-banana-3-prompts](https://github.com/BeatAPI/awesome-nano-banana-3-prompts) | MIT tooling + CC BY 4.0 captions; third-party prompts retain rights | link-only | 0 / 133 |
| [freebeatfit/awesome-nano-banana-3-prompts](https://github.com/freebeatfit/awesome-nano-banana-3-prompts) | MIT (code only) | link-only | 0 |
| [evalcases/awesome-nano-banana-3-cases](https://github.com/evalcases/awesome-nano-banana-3-cases) | none | link-only | 0 / 50 |
| [kibovrwa/nano-banana-3-prompts](https://github.com/kibovrwa/nano-banana-3-prompts) | none | link-only | 0 / 4 |
| [neshath/nano-banana-3-prompts](https://github.com/neshath/nano-banana-3-prompts) | none | link-only | 0 / 5 |
| [songtianlun/awesome-prompts](https://github.com/songtianlun/awesome-prompts) | MIT | full | 0 |
| [CoderLim/awesome-nano-banana-3-prompts](https://github.com/CoderLim/awesome-nano-banana-3-prompts) | MIT (third-party excluded) | watched | 0 |
| [sqwu/awesome-nano-banana-3](https://github.com/sqwu/awesome-nano-banana-3) | MIT (content belongs to original authors) | watched | 0 |

_Counts: full / link-only, by primary source. Duplicates found in several libraries are merged into one case and credited under "Also in" in data/prompts.json._

## How it works

`scripts/sync.py` clones every source in [`sources.yml`](sources.yml), parses it with a per-source parser, dedupes by post id, normalized prompt text and near-duplicate similarity, merges the best metadata from every copy, and only ever **adds** new cases. The [sync workflow](.github/workflows/sync.yml) runs daily at 09:00 Beijing time (01:00 UTC). Data lives in [`data/prompts.json`](data/prompts.json).

## 🔗 Friend links

| Community | About | Links |
| :--- | :--- | :--- |
| <img src="https://avatars.githubusercontent.com/linux-do" width="28" alt="LINUX DO"> **LINUX DO** | A community where possible begins — where makers and 佬友 hang out | [https://linux.do](https://linux.do) · [GitHub org](https://github.com/linux-do) |

## License

Code and curation: [MIT](LICENSE). Every entry keeps its source license and attribution (shown on each card). Link-only entries contain only our own titles/descriptions and links. Creators who want a case credited differently or removed: open an issue - we add it to `data/removed.json` and it will never be re-imported.

Nano Banana and Gemini are trademarks of Google LLC. This project is not affiliated with Google.
