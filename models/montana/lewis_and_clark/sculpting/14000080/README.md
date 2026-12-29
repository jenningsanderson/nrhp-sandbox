# 14000080 — Haight-Bridgwater House (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/14000080.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "Measuring twenty-four feet wide and forty-two feet deep"
- "Wood clapboard covers the exterior walls"
- "asphalt-shingle hipped roof, topped with a gabled peak"
- "gable-roofed kitchen extension constitutes the north side"
- "eight-and-one-half foot wide by six-foot deep enclosed entry off-center to the west"
- "narrow hipped back porch fills the ell at the north end of the east elevation"
- "porch features wood-shingled half-walls below ribbons of one-over-one wood-frame fixed windows"
- "roof displays boxed eaves with wood trim boards"
- "single metal stovepipe protrudes from high on the south side of the kitchen extension's west slope"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/14000080 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000080.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000080.pdf

## Materials / palette

Pale wood clapboard (colour inferred, no photo), asphalt-shingle hip+gabled peak, concrete foundation band, shingled porch half-walls. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 3.15 m, total 5.55 m.
Eave 3.15/gabled peak 5.55 one-story form; Overture ML 4.41m not used as eave, flagged.

## Anchor

GERS `8f990fb3-1e94-41f3-8054-5dd0283e3ccc`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.0415897, 46.6024976 (`models/model-anchors.json`),
never the NRHP locator point. Local frame u at 65.5° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: 7.32x12.80m evidence rectangle along footprint axes, hipped roof topped with gabled peak, north kitchen extension.
2. **Iteration 2** (`iteration-2.png`): Openings/features: enclosed south entry off-center west, east back-porch ell with ribbon windows, 1/1 windows each elevation, kitchen/vent windows.
3. **Iteration 3** (`iteration-3.png`): Refinement: boxed-eave band, window shingle awnings, stovepipe, porch steps/door, foundation band.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- TEXT-ONLY, no photo; colour inferred pale clapboard.
- Footprint merges house+garage/yard; evidence 24x42ft form along footprint axes.
- Contributing garage north omitted from single-building model.
- Exact hip/gable-peak junction interpreted from text.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.
