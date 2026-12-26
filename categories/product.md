# 🛍️ Product & e-commerce

[← Back to README](../README.md)

🍌 **Browse 3,700+ prompts in the [Nor Canvas prompt library](https://norcanvas.com/prompts)** - or try any prompt on [Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts), an infinite canvas for AI images with Nano Banana 3 (1K-8K, layers, transparent PNG) built in.

### Minimalist Food Packaging Blending Photorealism & Printed Line Art

<img src="../images/cd6faf4a2a.webp" alt="Minimalist Food Packaging Blending Photorealism & Printed Line Art" width="420">

`hex-lock` `layers` `text-render` · 4:3

> Seamlessly aligns a photorealistic flaky butter croissant emerging from a kraft bakery sleeve with minimalist black contour line art printed directly on the paper surface.

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Minimalist editorial studio flat-lay photograph on a pure matte off-white surface (#F7F5F0), 4:3 horizontal composition. A freshly baked golden-brown flaky butter croissant emerging halfway out of a sleek unbleached ivory kraft bakery paper sleeve. The exposed half of the croissant outside the paper bag is 100% hyper-realistic food photography with crisp laminated pastry layers and tiny crumbs; the concealed half inside the bag continues seamlessly as a clean minimalist black ink contour line-art illustration printed directly onto the paper sleeve, aligning perfectly edge-to-edge with the real croissant silhouette. Small refined black sans-serif typography printed in the lower-right corner of the paper bag reads "ATELIER FARINE · PARIS". The illustration stays strictly printed on the paper texture with subtle paper grain and soft directional morning window shadow, zero floating ink, witty modern luxury packaging design.
```

</details>

By [magiccodelab](https://github.com/magiccodelab) · Source [magiccodelab/awesome-nano-banana-3-prompts](https://github.com/magiccodelab/awesome-nano-banana-3-prompts/blob/main/prompts/007-minimalist-packaging-lineart-blend.json) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Four-brand grid

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/601ce36a53.jpg" alt="Four-brand grid" width="420">

`layers` `multi-ref` `svg`

<details open>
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

### Generate a brand-specific authenticity card

<img src="https://pbs.twimg.com/media/HZCmjkhWgAANvo1.jpg" alt="Generate a brand-specific authenticity card" width="420">

`svg` `text-render`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Front view

Brand: [BRAND NAME]

Ultra-luxury macro studio photograph of an exclusive vertical collector's authenticity card for the specified brand, presented flat-lay dead-center against a pure pitch-black void background with generous dark negative space around the edges.

Material & Color Adaptation: The card is crafted from ultra-heavyweight, tactile, matte cotton-rag archival paper with visible organic micro-fibers and fine mineral grain. The paper stock is dyed in a deep, moody, dark-luxury interpretation of the brand's iconic signature color palette—rich, velvety, and refined enough to feel like a bespoke collector's dark edition while unmistakably honoring the brand's colors. Sweeping across the lower two-thirds of the surface, intricate blind-debossed guilloché contour waves are deeply pressed into the paper fibers, forming sculptural ridges that catch grazing light.

Centerpiece Seal: Positioned in the exact center is a richly detailed, three-dimensional hot-stamped metallic foil authenticity medallion with an octagonal scalloped border and fine radiating fluted security ridges. At the recessed center of the medallion sits the brand's unmistakable iconic emblem/logo embossed in crisp high relief, encircled by micro-engraved rim text reading "AUTHENTIC • CERTIFIED". The metallic finish of the seal and foil accents (such as brushed champagne gold, liquid platinum, burnished copper, or dark chrome) automatically harmonizes with the brand's visual identity, showing realistic beveled edges, subtle micro-grain, and luminous specular reflections.

Typography & Footer: Near the upper section, the brand's official wordmark is deeply debossed in matching metallic foil, partially veiled in shadow so only the razor-sharp metallic edges glint subtly in the dark. Along the bottom edge, balanced minimalist print details are stamped in crisp micro-foil: a tiny, refined two-line authenticity statement on the lower left and a delicate handwritten-style metallic signature flourish paired with a subtle edition mark on the lower right.

Lighting & Physics: Dramatic low-key chiaroscuro studio lighting. A soft, directional raking light enters from the lower right, skimming diagonally across the card to expose the raw paper fibers, cast delicate micro-shadows inside the debossed wave grooves, and ignite iridescent metallic glints across the 3D seal. The illumination falls off smoothly into deep, velvety darkness toward the top of the card, blending naturally into the black background.

Camera & Composition: Shot straight overhead on a medium-format camera with a 100mm macro lens, razor-sharp focus across paper grain and metallic embossing, authentic optical light falloff, high micro-contrast, zero artificial plastic gloss, pure luxury print editorial aesthetic. Vertical 3:4 aspect ratio.
```

</details>

By [@AmirMushich](https://x.com/AmirMushich) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/generate-a-brand-specific-authenticity-card-c062.md) (CC-BY-4.0) · [Original post](https://x.com/AmirMushich/status/2130392121224081425) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Coffee bag with spilled beans

<img src="https://banana3.pro/prompts/coffee-bag-dark-roast.webp" alt="Coffee bag with spilled beans" width="420">

`text-render`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Product photograph of a stand-up matte black coffee bag with a simple cream paper label that reads "DARK ROAST" in clean serif capitals, and nothing else printed on it. The bag stands on a dark wooden counter with roasted coffee beans spilling from a small scoop in front of it, a ceramic cup of black coffee steaming to one side. Moody morning window light, rich browns, natural texture on the beans and paper. No other text.
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#coffee-bag-dark-roast) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Exploded-View Wireless Earbuds Feature Graphic

<img src="../images/4a2ae1db14.webp" alt="Exploded-View Wireless Earbuds Feature Graphic" width="420">

`hex-lock` · 16:9 · 4K

> Renders an Apple-style precision exploded engineering view of wireless earbuds with clean leader lines and technical callout labels.

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Ultra-clean studio commercial product render showing an exploded mechanical view of a flagship matte-titanium wireless earbud suspended diagonally against a smooth neutral studio gradient (#F1F5F9 to #CBD5E1). Clearly separated internal components aligned along a central axis: outer acoustic mesh, 11mm beryllium dynamic driver, precision copper voice coil, ANC microphone module, and sculpted silicone ear tip. Add razor-thin dark slate leader lines (#334155) pointing to crisp minimalist labels: '11mm Beryllium Driver', 'Hybrid ANC 48dB', 'Titanium Acoustic Shell'. Precision industrial design lighting, 4K sharpness.
```

</details>

By GetNanoBanana3 · Source [liamghenry/awesome-nano-banana-3-prompts](https://github.com/liamghenry/awesome-nano-banana-3-prompts/blob/main/data/prompts/ecommerce-marketing.json#ecom-exploded-tech-earbuds) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Art-direct a macro product photograph

<img src="https://pbs.twimg.com/media/HZDMajrWQAA0LJ7.jpg" alt="Art-direct a macro product photograph" width="420">

`svg`

<details open>
<summary><b>📋 Prompt</b></summary>

```text
SUBJECT: [YOUR BRAND/PRODUCT]

[1. ART DIRECTION & SUBJECT INTERPRETATION]
Ultra-premium editorial industrial design macro photograph capturing an iconic tactile fragment of the SUBJECT.
If SUBJECT is a brand alone, automatically select that brand's most iconic flagship physical product and isolate its single most recognizable engineering or craftsmanship detail, strictly faithful to the brand's true design language, signature colorway, materials, and authentic subtle hardware markings.
If SUBJECT is a product or object, envision a museum-grade flagship industrial design edition of it and isolate its most sculptural, tactile hero detail.
If SUBJECT is a brand + product, render the authentic signature micro-architecture of that exact product.
Never show the full product centered in a catalog packshot. Show only a tightly cropped 15%–25% architectural fragment of the object, transforming a small functional detail (such as a knurled dial, chamfered edge, recessed acoustic mesh, stitched joint, precision seam, lens ring, turbine fin, or woven contour) into a monumental sculptural composition.

[2. UNCONVENTIONAL CAMERA ANGLE & FRAMING]
Choose one bold, unexpected, high-design editorial macro angle that best reveals the 3D sculptural relief of this specific SUBJECT:
either a steep oblique grazing angle (15°–30°) skimming across repeating micro-geometry into rapid depth, an exact 90-degree orthographic profile splitting the frame against generous clean negative space, an asymmetric rising-horizon corner crop, a dramatic 35-degree tilted diagonal composition, or a full-bleed edge-to-edge topographic material landscape with zero background.
Create strong graphic tension through asymmetry, deliberate edge cropping, and decisive figure-ground balance.

[3. EXTREME MATERIALITY & MICRO-SURFACE TACTILITY]
Obsessive, hyper-tactile physical realism — surfaces so richly detailed they look irresistibly touchable. Emphasize the close juxtaposition of 2–3 contrasting authentic finishes native to the SUBJECT (for example: bead-blasted matte metal meeting a razor-thin mirror-chamfered bezel; directional brushed or radially spun metallic micro-grooves beside supple pebbled leather, knitted textile fibers, open-pore wood grain, precision diamond knurling, or soft-touch matte elastomer).
Render true sub-millimeter manufacturing precision: tight 0.2mm assembly seams with dark ambient occlusion shadows, microscopic surface grain, realistic Fresnel edge reflections, crisp micro-bevels, and fine engraved, embossed, or woven brand/technical details that naturally follow the 3D surface curvature and light falloff.

[4. STUDIO LIGHTING & SCULPTURAL CONTRAST]
Master-level luxury commercial tabletop lighting. Use a large overhead and grazing diffused stripbox to paint smooth, liquid specular roll-offs and anisotropic light gradients across curved surfaces and metallic ridges. Place tight black flags (negative fill) just out of frame to carve deep, velvety contact shadows inside recessed ports, grooves, seams, and knurled textures, giving the materials dense physical weight and 3D relief.
Backdrop: select the most high-contrast minimal studio environment for the SUBJECT's palette — either seamless bright alabaster-white/cool-gray studio negative space, a deep velvety obsidian/warm-espresso dark gradient void, or zero background (full-bleed surface crop).

[5. CAMERA, LENS & 3D DEPTH PHYSICS]
Shot on a medium-format digital studio camera (Hasselblad / Phase One) with a 120mm macro prime lens. Extremely crisp, razor-thin plane of focus locked strictly onto the primary micro-textured hero edge or tactile focal point, transitioning naturally into creamy, physically accurate optical bokeh across both closer foreground edges and receding background geometry to maximize the sensation of 3D space and macro scale.
Authentic photographic rendering: natural optical micro-contrast, true lens physics, ultra-fine organic sensor texture, calibrated editorial color grading. Strictly avoid glossy CGI plastic sheen, artificial neon rim lights, floating dust clichés, water droplets, busy lifestyle props, or full-object e-commerce framing.
```

</details>

By [@AmirMushich](https://x.com/AmirMushich) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/art-direct-a-macro-product-photograph-c011.md) (CC-BY-4.0) · [Original post](https://x.com/AmirMushich/status/2130427864667615647) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Four-panel layout · GPT 2.6

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/8c47beb1bb.jpg" alt="Four-panel layout · GPT 2.6" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
2x2 grid, Ai invents new never seen viral products <LATENT_FRICTION_TO_VIRAL_PRODUCT>
INPUT ::
SUBJECT=[OPTIONAL]
PROBLEM=[OPTIONAL]
AUDIENCE=[OPTIONAL]
ROLE ::
Consumer anthropologist +
experimental product inventor +
industrial engineer +
viral visual storyteller.
PHASE_01 :: AUTONOMOUS FRUSTRATION RESEARCH
Analyze SUBJECT or discover a relevant
everyday human frustration.
IF research tools available:
    investigate actual user complaints
    examine existing product limitations
    identify awkward daily activities
    compare adjacent solutions
    detect recurring inconveniences
ELSE:
    use plausible familiar annoyances
    without inventing research findings.
FRICTION_GRAPH = {
    activity,
    expected_outcome,
    annoying_obstacle,
    repeated_behavior,
    existing_workaround,
    potential_improvement
}
PHASE_02 :: PRODUCT OPPORTUNITY
Find problems that are:
    immediately relatable
    visually understandable
    surprisingly specific
    not adequately solved in the proposed way
    suitable for a clever physical mechanism
Generate 20 distinct problem-solution ideas.
PHASE_03 :: INVENT
For each problem:
    PRODUCT =
        unexpected_physical_solution(
            problem,
            subject_affordances,
            user_behavior
        )
Prefer mechanisms that are:
    conceptually simple
    physically plausible
    visually unusual
    easy to demonstrate
    amusing without explanation
PHASE_04 :: SELECTION
WINNER = argmax(
    novelty
  × useful_function
  × demonstration_clarity
  × relatable_absurdity
  × engineering_plausibility
)
PHASE_05 :: ENGINEERING
Infer:
    actual product geometry
    materials
    fasteners
    operating components
    user interface
    scale
    activation mechanism
    physical contact
    manufacturing logic
The mechanism must visibly contribute
to the intended function.
PHASE_06 :: DECISIVE DEMONSTRATION
SCENE = infer_natural_use_environment(WINNER)
USER = infer_intended_operator(WINNER)
ACTION = show_product_actively_solving_problem()
Capture the moment where the product's
purpose becomes visually obvious.
PHASE_07 :: PHOTOGRAPHY
One authentic-looking candid smartphone photo.
Natural environment and lighting.
Believable product construction.
Unposed user behavior.
Correct anatomy and gravity.
Realistic product-to-user scale.
Slightly imperfect photographic composition.
The unusual gadget is the only extraordinary
element in an otherwise ordinary moment.
NO ::
    hard-coded product types
    fixed wearables
    random mechanical attachments
    futuristic showroom
    concept art
    infographic panels
    fake product certifications
    text overlays
OUTPUT ::
One spectacularly believable viral-worthy
product invention caught in everyday use.
</LATENT_FRICTION_TO_VIRAL_PRODUCT>
```

</details>

By [@Gdgtify](https://x.com/Gdgtify) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1843.md) (CC-BY-4.0) · [Original post](https://x.com/Gdgtify/status/2134710428165157314) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Trucker cap mockup

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/gallery-16x9/c8d8ab96-065183.jpg" alt="Trucker cap mockup" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
A professional close-up, rear-view product mockup photo of a woman wearing a two-tone trucker hat backwards, with the white front panel facing the camera and clearly visible, and the black brim and mesh back oriented toward the front. Her blonde hair is styled in a loose, thick braid. Her right hand is raised to touch the side of the hat, showcasing several rings on her fingers and a stack of chunky silver link bracelets and cuffs on her wrist. She is wearing a plain sage green t-shirt. Soft, flattering studio lighting, crisp realistic fabric and jewelry details, clean commercial product photography, and a soft-focus neutral-toned textured wall background with shallow depth of field.
```

</details>

By [@heathergreen](https://x.com/heathergreen) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-913.md) (CC-BY-4.0) · [Original post](https://x.com/heathergreen/status/2131841520492065183) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### History in four scenes

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/a223e4f3aa.jpg" alt="History in four scenes" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
2xs grid, 16:9, do this for 4 days that changed history: TOPIC=[...]

Create one vintage mid-century modern illustration about TOPIC.

Preserve the visual DNA of 1950s–60s atomic-age commercial illustration:

- flat geometric shapes
- angular stylized subjects
- elongated tapered proportions
- asymmetrical decorative composition
- boomerang curves
- diamonds
- wedges
- starbursts
- thin rods
- floating abstract wall panels
- elegant negative space
- limited retro color palette
- strong silhouette
- no realism
- no conventional shading

PHASE 1 — SUBJECT INFERENCE

Infer 1–3 visually iconic subjects from TOPIC.

They may be:

people
animals
machines
foods
buildings
plants
tools
vehicles
objects
symbols
abstract concepts

Do not force characters.

PHASE 2 — GEOMETRIC REDUCTION

Translate every subject into a small vocabulary of:

triangles
diamonds
ovals
tapered columns
sharp wedges
curved boomerangs
circles
rectangles
asymmetrical polygons

Preserve recognition through silhouette and signature features,
not detail.

PHASE 3 — SUPPORTING PROPS

Infer topic-specific objects.

Examples:

music
→ instruments / records / stands / speakers

science
→ flasks / microscopes / diagrams / apparatus

cooking
→ pans / bowls / utensils / ingredients

architecture
→ drafting tools / models / plans / chairs

space
→ telescope / planet / satellite / orbit motif

gardening
→ pots / shears / leaves / watering can

sports
→ equipment / scoreboard / footwear / trophy

Infer equivalent props for any other topic.

PHASE 4 — ATOMIC MODERNIZATION

Translate the selected props into mid-century stylized forms.

Straight objects may become tapered.
Curves may become boomerang-like.
Patterns may become diamonds.
Lights may become starbursts.
Circular systems may become orbital motifs.
Furniture may become thin-legged asymmetrical structures.

Do not add motifs randomly.

PHASE 5 — COMPOSITION

Construct a decorative vertical still-life or compact narrative scene.

Use:
one dominant central mass
+
1–3 tall vertical elements
+
small lower objects
+
one or two abstract background panels

Maintain strong asymmetrical balance.

PHASE 6 — COLOR

Use a restrained mid-century palette.

Prefer:
mustard
ochre
turquoise
teal
cream
olive
rust
burgundy
black

Adapt hues slightly to TOPIC while preserving vintage harmony.

No gradients.
No glossy surfaces.
No realistic lighting.
No photographic textures.

The result should feel like a forgotten 1958 advertising illustration,
magazine spot art, cocktail-era poster, or atomic-modern decorative print.

Do not hard-code cats, cocktails, bottles, bar furniture,
mustard backgrounds, or bow ties.

Preserve the STYLE.
Reinvent all semantic elements from TOPIC.
```

</details>

By [@Gdgtify](https://x.com/Gdgtify) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1855.md) (CC-BY-4.0) · [Original post](https://x.com/Gdgtify/status/2135032293647679712) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Lipstick trio on rose acrylic

<img src="https://banana3.pro/prompts/lipstick-trio-rose-acrylic.webp" alt="Lipstick trio on rose acrylic" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Beauty product photograph of three unbranded lipsticks in brushed gold cases, uncapped to show creamy bullets in nude, rose and deep berry. They stand on a glossy rose-pink acrylic surface with soft reflections, a few loose petals around them, against a blush gradient backdrop. Soft diffused key light from the left with a crisp highlight on the metal. Macro-level detail in the lipstick texture, no text, no logos.
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#lipstick-trio-rose-acrylic) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Granola bar packaging shot

<img src="https://banana3.pro/prompts/granola-bar-packaging.webp" alt="Granola bar packaging shot" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Packaging photograph for a fictional snack. A single granola bar in a matte kraft-paper wrapper with a simple illustrated oat sprig and the words "OAT & HONEY" printed in dark brown capitals across the front. Beside it, one unwrapped bar broken in half shows clusters of oats, honey and almonds. Warm wooden table, honey dipper and a scatter of oats, soft morning side light. No other text, no logos.
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#granola-bar-packaging) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Headphones on pastel color blocks

<img src="https://banana3.pro/prompts/beige-headphones-color-blocks.webp" alt="Headphones on pastel color blocks" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Playful tech product photograph of over-ear wireless headphones in matte sand-beige with soft cushioned ear cups, resting at an angle on a stack of pastel geometric blocks: a mint cylinder, a peach cube and a pale yellow arch. Plain pastel blue backdrop, bright soft light with gentle shadows, clean commercial style. Visible fine texture on the fabric headband and ear pads. No logos, no text.
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#beige-headphones-color-blocks) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Combine a dress image and a model image

<img src="../images/98363582a2.webp" alt="Combine a dress image and a model image" width="420">

🖼️ ref

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment.
```

</details>

By [Google (Gemini API docs — Nano Banana image generation)](https://ai.google.dev/gemini-api/docs/image-generation#4-advanced-composition-combining-multiple-images) · Source [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts#g-60) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Product labels that follow the camera

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/b91ab4a29e.gif" alt="Product labels that follow the camera" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Make one full bleed photoreal campaign product photograph, horizontal 4:3. Show a single tall standard cylindrical beverage can, satin vermilion red enamel with bare silver rolled rims and bright tactile cold condensation droplets especially on the edges, hovering tilted 11 degrees clockwise at center. An exuberant frozen arc of sparkling clear soda surges up BEHIND it from bottom left, droplets catching like diamonds, two thin backlit blood orange wheels partly cropped far to the sides. Saturated sun-orange seamless backdrop darkening to deep warm red in one corner. Hard sparkling highlights, punchy modern Italian aperitivo campaign, camera at can mid-height. Show the whole can occupying 83% of picture height with a solid uninterrupted blank red front. An unbranded blank packaging prototype with absolutely nothing printed or embossed on the product. No letters, no label, no text, no logo, no watermarks or graphics anywhere. One product only. No hands. Frame the complete hero product with all edges visible, tack sharp across the entire front surface. Shot on medium format, real optical detail and material imperfections.
```

</details>

By [@gokayfem](https://github.com/gokayfem) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-1685.md) (CC-BY-4.0) · [Original post](https://github.com/gokayfem/imprint-glsl) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Sneaker on a concrete pedestal

<img src="https://banana3.pro/prompts/sneaker-concrete-pedestal.webp" alt="Sneaker on a concrete pedestal" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Product hero shot of a chunky running sneaker in off-white mesh with pale lilac and soft grey panels, standing on a round raw-concrete pedestal. The background is a smooth lilac-to-peach gradient, with one hard spotlight from above casting a crisp shadow down the pedestal. Three-quarter side view, every stitch and mesh texture sharp, a slightly heroic low camera angle. No logos, no brand marks, no text.
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#sneaker-concrete-pedestal) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### White leather sneaker on grey

<img src="https://banana3.pro/showcase/sneaker.webp" alt="White leather sneaker on grey" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Studio product photo of a single plain white leather low-top sneaker with no logos and no text, three-quarter side view, on a seamless light grey background, soft even lighting, gentle shadow, crisp stitching detail
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#white-sneaker-studio) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Green-dial watch on wet slate

<img src="https://banana3.pro/prompts/green-dial-watch-slate.webp" alt="Green-dial watch on wet slate" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Luxury product photograph of a minimalist stainless steel wristwatch with a deep green sunburst dial and plain baton hour markers, no brand name or text on the dial. It lies on a dark wet slate surface scattered with fine water droplets. A single narrow strip light grazes the case and creates a sharp highlight along the bezel, the rest falls into soft darkness. Macro detail, rich contrast, true metal reflections.
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#green-dial-watch-slate) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Skincare flat lay with eucalyptus

<img src="https://banana3.pro/prompts/skincare-flatlay-eucalyptus.webp" alt="Skincare flat lay with eucalyptus" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Top-down flat lay for a skincare brand's social feed: a frosted glass dropper bottle, an open jar of white cream with a smooth swirl, and a squeeze tube, all in matching soft white packaging with blank labels. They are arranged on pale travertine with eucalyptus sprigs, a folded linen cloth and a few water droplets. Bright, soft natural daylight with delicate shadows, calm spa mood, no text, no logos.
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#skincare-flatlay-eucalyptus) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Amber perfume bottle in desert light

<img src="https://banana3.pro/prompts/amber-perfume-desert-light.webp" alt="Amber perfume bottle in desert light" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Fragrance campaign still life of a heavy faceted glass perfume bottle filled with amber liquid, with a smooth stone-colored cap and a plain label-free surface. It stands on a rippled sand dune sculpture in a studio, with warm late-sun light coming in low from the side so the glass throws a glowing golden caustic shadow across the sand. Minimal, warm and luxurious, crisp edges on the glass, no text, no logos.
```

</details>

By xianzhi2023 · Source [xianzhi2023/nano-banana-3-prompts](https://github.com/xianzhi2023/nano-banana-3-prompts/blob/main/prompts-full.json#amber-perfume-desert-light) (MIT) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Fabric detail · 3:4

<img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/nb3/gallery-16x9/345cc03d15.jpg" alt="Fabric detail · 3:4" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Photorealistic portrait of a man in a deep plum kaftan with gold embroidery in a perfume atelier, holding an amber bottle to the light, brass still and amber bottles behind him, golden scent ribbons in the air, vertical 3:4, no text.
```

</details>

By [@createwithabs](https://x.com/createwithabs) · Source [EvoLinkAI/Awesome-Nano-Banana-3-prompt-library](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-prompt-library/blob/main/nano-banana-3/usecases/nb3-2178.md) (CC-BY-4.0) · [Original post](https://x.com/createwithabs/status/2136448753955401929) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Studio product shot of a matte black ceramic mug

<img src="../images/f603e85ae4.webp" alt="Studio product shot of a matte black ceramic mug" width="420">

<details open>
<summary><b>📋 Prompt</b></summary>

```text
A high-resolution, studio-lit product photograph of a minimalist ceramic coffee mug in matte black, presented on a polished concrete surface. The lighting is a three-point softbox setup designed to create soft, diffused highlights and eliminate harsh shadows. The camera angle is a slightly elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with sharp focus on the steam rising from the coffee. Square image.
```

</details>

By [Google (Gemini API docs — Nano Banana image generation)](https://ai.google.dev/gemini-api/docs/image-generation#4-product-mockups-commercial-photography) · Source [borealbit/awesome-nano-banana-3-prompts](https://github.com/borealbit/awesome-nano-banana-3-prompts#g-53) (CC-BY-4.0) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

### Amazon KDP Clean Black-Ink Coloring Interior (Zero Grayscale Shading)

`hex-lock` · 3:4 · 2K

<details open>
<summary><b>📋 Prompt</b></summary>

```text
Black-and-white adult coloring book interior page illustration, 3:4 portrait trim with generous clean white outer page margins. Subject: a cozy enchanted apothecary greenhouse filled with labeled botanical apothecary jars, hanging terracotta planters, climbing ivy vines, and a sleeping tabby cat on a wooden potting bench. Render strictly in crisp, uniform-weight solid black ink outlines (#000000) on a pure flat white background (#FFFFFF) with completely closed enclosed regions ready for markers or colored pencils. Strictly NO grayscale shading, NO gradients, NO crosshatching, NO filled black shadows, NO stippling, and NO borders.
```

</details>

By @plykitai · Source [plykitai/awesome-nano-banana-3-prompts](https://github.com/plykitai/awesome-nano-banana-3-prompts#plykit-nb3-kdp-coloring-300dpi) (MIT (own blueprints only)) · 👉 **[Try it on Nor Canvas](https://norcanvas.com/image?utm_source=github&utm_medium=awesome-nano-banana-3-prompts)**

## More cases (link to original)

_These sources do not license prompt text for redistribution, so we only list the case and link to the original._

| Case | Author | About | Links |
|---|---|---|---|
| Car rendered from a three-pose reference sheet | [@asakouhinomu](https://x.com/asakouhinomu) | Product & e-commerce case - see the original for the full prompt. | [Original post](https://x.com/asakouhinomu/status/2132068963035353446) · [evalcases](https://github.com/evalcases/awesome-nano-banana-3-cases/blob/main/cases/three-pose-reference-generation.md) |
| A terracotta jar in window light | @Peter05704721 (hx23840) | Product & e-commerce case - see the original for the full prompt. | [Original post](https://github.com/hx23840/Awesome-Nano-Banana-3/blob/e99748926989065a0e00a33e54462b1faca0135a/benchmarks/outputs/nb3/04-ecommerce-packaging-logo-lock.jpg) · [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/terra-skincare-jar.md) |
| A desk arranged in front of a mirror | @Peter05704721 (hx23840) | Product & e-commerce case - see the original for the full prompt. | [Original post](https://github.com/hx23840/Awesome-Nano-Banana-3/blob/e99748926989065a0e00a33e54462b1faca0135a/benchmarks/outputs/nb3/07-strict-spatial-logic-reflection.jpg) · [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/mirror-on-a-desk.md) |
| Rough Napkin Sketch → Photoreal Industrial Render | @halshin (hal-shin) | Product & e-commerce case - see the original for the full prompt. | [Original post](https://github.com/hal-shin/nano-banana-3-showcase/blob/main/compare/images/37-sketch-to-render-nb3.jpg) · [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/halshin-37-sketch-to-render.md) |
| Ink-filled teacup and its mirror reflection | @vectro | Product & e-commerce case using multi-ref - see the original for the full prompt. | [Original post](https://x.com/vectro/status/2130523745999565283) · [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/ink-filled-teacup-and-its-mirror-reflection.md) |
| The watchmaker’s wrist | @Peter05704721 (hx23840) | Product & e-commerce case using 8k - see the original for the full prompt. | [Original post](https://github.com/hx23840/Awesome-Nano-Banana-3/blob/e99748926989065a0e00a33e54462b1faca0135a/benchmarks/outputs/nb3/02-8k-skin-and-watch-macro.jpg) · [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/watchmaker-wrist.md) |
| Luxury walk-in closet at night | [@DavidLi36143625](https://x.com/DavidLi36143625) | Product & e-commerce case using multi-ref, transparent - see the original for the full prompt. | [Original post](https://x.com/DavidLi36143625/status/2130364982282043650) · [ailingqu](https://github.com/ailingqu/awesome-nano-banana-3-prompts#nb3-0013) |
| Nano Banana 3: 2×2 Maps for a WebGL Holo Card | [@Moblacksoil](https://x.com/Moblacksoil) | Product & e-commerce case - see the original for the full prompt. | [Original post](https://x.com/Moblacksoil/status/2131203966725963832) · [evalcases](https://github.com/evalcases/awesome-nano-banana-3-cases/blob/main/cases/moblacksoil-nano-banana-3-holo-card-maps.md) |
| Pocket Modular Synthesizer | @halshin (hal-shin) | Product & e-commerce case - see the original for the full prompt. | [Original post](https://github.com/hal-shin/nano-banana-3-showcase/blob/main/compare/images/08-modular-synth-nb3.jpg) · [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/halshin-08-modular-synth.md) |
| Gulab jamun served in a metal bowl | @chaturvedikun | Product & e-commerce case - see the original for the full prompt. | [Original post](https://x.com/chaturvedikun/status/2130504662990401626) · [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/gulab-jamun-served-in-a-metal-bowl.md) |
| Invented hybrid products in a 2×2 grid | [@Gdgtify](https://x.com/Gdgtify) | Product & e-commerce case - see the original for the full prompt. | [Original post](https://x.com/Gdgtify/status/2131020609782235646) · [ailingqu](https://github.com/ailingqu/awesome-nano-banana-3-prompts#nb3-0043) |
| Restyle a necklace photo with the saved @accessory preset | [@google_gemini](https://note.com/google_gemini) | Product & e-commerce case - see the original for the full prompt (needs a reference image). | [Original post](https://note.com/google_gemini/n/nc1568ff857f6#f6f1378e-8685-4821-8682-585856779c07) · [ailingqu](https://github.com/ailingqu/awesome-nano-banana-3-prompts#nb3-0130) |
| 3D-Printed Hardware Exploded Assembly Sheet | @halshin (hal-shin) | Product & e-commerce case using layers - see the original for the full prompt. | [Original post](https://github.com/hal-shin/nano-banana-3-showcase/blob/main/compare/images/40-3dprint-exploded-nb3.jpg) · [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/halshin-40-3dprint-exploded.md) |
| Magenta Smooche color-changing foundation bottle | [@i](https://x.com/i) | Product & e-commerce case - see the original for the full prompt. | [Original post](https://x.com/i/status/2132209268913029409) · [evalcases](https://github.com/evalcases/awesome-nano-banana-3-cases/blob/main/cases/magenta-smooche-foundation-bottle.md) |
| A seaside destination framed inside a camera lens | @Naiknelofar788 | Product & e-commerce case using 8k, svg, text-render - see the original for the full prompt. | [Original post](https://x.com/Naiknelofar788/status/2130528977622311152) · [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/a-seaside-destination-framed-inside-a-camera-lens.md) |
| Product shot | kibovrwa | Product & e-commerce case - see the original for the full prompt. | [kibovrwa](https://github.com/kibovrwa/nano-banana-3-prompts#2-product-shot) |
| Kiri Matcha Brand Identity Flat-Lay | @halshin (hal-shin) | Product & e-commerce case - see the original for the full prompt. | [Original post](https://github.com/hal-shin/nano-banana-3-showcase/blob/main/compare/images/24-matcha-brand-flatlay-nb3.jpg) · [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/halshin-24-matcha-brand-flatlay.md) |
| A sedan parked outside a modern house | @Ufdcqg | Product & e-commerce case - see the original for the full prompt. | [Original post](https://x.com/Ufdcqg/status/2130524904340570213) · [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/a-sedan-parked-outside-a-modern-house.md) |
| A single banana in soft window light | @review_71 | Product & e-commerce case - see the original for the full prompt. | [Original post](https://x.com/review_71/status/2130362834643222754) · [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/a-single-banana-in-soft-window-light.md) |
| Macro Tonkotsu Ramen Physics | @halshin (hal-shin) | Product & e-commerce case - see the original for the full prompt. | [Original post](https://github.com/hal-shin/nano-banana-3-showcase/blob/main/compare/images/06-tonkotsu-ramen-nb3.jpg) · [BeatAPI](https://github.com/BeatAPI/awesome-nano-banana-3-prompts/blob/main/prompts/halshin-06-tonkotsu-ramen.md) |
