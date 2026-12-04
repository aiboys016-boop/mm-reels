# 01 — Image and visual formula

## Goal and evidence

Translate an arbitrary new script into original scene visuals using broad traits observed in both references, not a copy of a reference shot, text or identity. The snake and CO videos mix realistic-looking narrative scenes, isolated object/exhibit views, and simplified internal/biological explanations. These are sampled observations; the source creator's actual image prompts, model, seed, renderer, 3D scene and source assets are unknown.

The stills in `../visual-references/` are optional low-resolution examples. They make color, framing and layers easier to understand **if** the new AI/tool can inspect images. A written brief can be produced without them, but exact visual matching cannot be guaranteed. Their original captions are part of the source; do not copy them into new material.

## Three visual modes — choose as the script needs

1. **Human/location mode:** original person(s) and a plausible place, purposeful action or hold, foreground/midground/background, coherent geography, grounded props, light and shadows. Use a close shot, medium shot or establish only when that helps the story.
2. **Object/exhibit mode:** visually isolate the hero prop or concept on a clean board/surface; let a number, comparison or label explain a single fact. Sources often use warm mustard boards, but new color/design may differ.
3. **Mechanism/diagram mode:** connect the real prop to a macro, cutaway, diagram or particles. Maintain the same visual anchor where possible. Label metaphors; color or model scale does not prove biological/scientific reality. Verify important claims.

Not every project requires all three. Examples from sources: snake night/exhibit/medical diagrams; CO bedroom/coal board/molecule. Blue night and warm interiors, neutral plus accent text and subtle paper/grain are tendencies, not a required palette or plug-in.

## Per-shot image brief

Before any image-generation call, record:

- **Purpose:** what the viewer must understand; relevant exact script and facts.
- **Subject and identity:** original subject, age/clothing/features if relevant, stable ID and expression/pose; preserve identity across shots without assuming a generated face will remain consistent.
- **Place and anchor prop:** location, distinctive material/color/shape, orientation and object state before/after the scene. Reuse IDs and list whether real assets are present, planned or missing.
- **Action state:** this still is the opening pose, a transition anchor or ending pose. A single still is not the action. Identify separately movable hand, prop, body, background, effects and shadow if animation is required.
- **Composition:** chosen aspect; camera angle/shot size, visible foreground/midground/background, main focal point, depth and mobile-safe caption area. Avoid obscuring the key action with type.
- **Light, material and palette:** realistic-looking texture, key light direction, motivated highlights, coherent contact shadow; palette that suits the topic. Lens/depth-of-field are creative choices, not recovered camera settings.
- **Continuity and rights:** start equals prior ending where appropriate; preserve object identity, positions, direction and light across cuts. Use original designs and licensed/authorized references.
- **Output and QA:** base image vs transparent cutout vs background, editable layers or true 3D geometry; exact resolution and source/license; inspect hand anatomy, spatial layout and duplicate props.

Create a clear background, character/hand and hero-prop plan when independent movement is needed. If the image tool cannot give usable transparency or separable parts, use a suitable cutout/compositing/rig workflow or state the limitation. Do not call a flattened still a ready articulated rig. True 3D camera/parallax requires suitable geometry/depth; if an effect is only 2.5D, say so.

## Copy-ready original image prompt template

Use for **one scene/one image**, customize all brackets; do not request a grid of alternatives inside the image. When multiple separately movable assets are needed, make a separate asset brief/output for each.

> Create one original [ASPECT] frame for a [TOPIC] explainer. Scene purpose: [WHAT THE VIEWER UNDERSTANDS]. Show [ORIGINAL SUBJECT AND IDENTITY] in [LOCATION], with [HERO OBJECT AND OPENING POSE]. [PRIMARY VISIBLE STATE; the motion will be animated separately]. Composition: [FOREGROUND], [MIDGROUND], [BACKGROUND], [FRAMING/CAMERA ANGLE], [SPACE RESERVED FOR LATER CAPTION]. Lighting: [KEY LIGHT DIRECTION, SHADOW], colors/materials: [PALETTE AND SURFACES], mood [MOOD]. Keep [CONTINUITY ANCHORS] consistent with [APPROVED PRIOR ASSET IDS]. Produce [BACKGROUND / CHARACTER / PROP / ONE COMPOSITE] as appropriate; use no baked caption if text is planned as a separate layer. Original design, believable scale and contact. Avoid unintended extra subjects, duplicated props, malformed hands, grids, source logos/watermarks and copying a reference frame.

A negative list is a creative tool, not a guarantee. Don't ban a deliberately planned effect (e.g. transition blur) merely because it is undesirable elsewhere. Generate titles/captions as a separate editable graphics layer where the production tool supports it; check spelling and safe areas.

## Example (fictional, not a source reconstruction)

**Brief:** A brass key lies on a wooden table; a hand will later approach and pick it up. Keep the same key and table from shot to shot.

**Base prompt:** “One original vertical realistic-looking scene, a single brass key on an uncluttered wooden tabletop, soft warm side light, grounded shadow, shallow visual depth and a clean upper margin for a later caption. No hand in this background plate, no text, no grid, no watermark. Preserve this key's shape for later shots.”

**Separate needs:** A compatible hand/arm and key cutout/rig, contact/occlusion and an independently planned camera. If the tool only makes a composite still, note that limitation; the still does not prove the hand or key can animate.
