# 95000382 — Stearns Hall (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/95000382.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "one and a half story balloon-framed barn form building"
- "east-west orientation with the main facade facing east"
- "rectangular massing and gambrel roof"
- "eaves have a box cornice and the roof is finished with cut wooden shingles"
- "entire exterior of the building is covered with narrow lap siding"
- "central entrance with a wooden panel door and two window openings placed symmetrically above it"
- "south elevation originally had three window placements with high fixed 3-pane units but today only two are visible"
- "Along the north side, a one-story shed roof addition was added that runs the length of the building"
- "Two original chimneys still project above the roofline"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/95000382 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000382.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000382.pdf

## Materials / palette

Narrow lap siding (clapboard texture, weathered), cut wood-shingle gambrel roof, stone/concrete foundation, boarded windows dark accent. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 3.4 m, total 7.19 m.
Eave 3.4/gambrel ridge 7.19 (index); chimney tops exceed ridge, noted.

## Anchor

GERS `69134957-3429-43f3-a42c-2f32e69a35c0`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.2765658, 47.2076923 (`models/model-anchors.json`),
never the NRHP locator point. Local frame u at 24.5° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: rectangular barn block + full-length north shed addition, two-stage gambrel roof, foundation/water-table band.
2. **Iteration 2** (`iteration-2.png`): Openings/features: east central door + two symmetric upper windows, south high windows, north addition tall windows + NW entrance, west door/window.
3. **Iteration 3** (`iteration-3.png`): Refinement: box cornice, two chimneys + stovepipe, boarded third south window panel, cement stoop/pad.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- Outhouse west separate contributing structure, not modeled.
- Boarded windows dark accent; deterioration/shingle loss not modeled.
- Main/addition width split interpreted within footprint.
- Distant photo unusable; facade from text.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.
