# 05000883 — Gilpatrick--Root House (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/05000883.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "one and one-half story brick building on a rubble stone foundation"
- "front gable portion to the north, and a side-gabled south bay"
- "single story shed-roofed porch within the ell shelters the entrance"
- "kitchen bay, located at the west (rear) side of the house ... boasts a hipped roofline"
- "wide, boxed eaves add drama to the building"
- "ribbon of three double-hung windows ... grace the first story of the north bay"
- "diamond-light sidelights flank the paneled wood entry door"
- "gabled dormer protrudes from the roof slope"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/05000883 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000883.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000883.pdf

## Materials / palette

Stuccoed brick cream (plain), dark steep shingle roofs, rubble stone foundation band, diamond-light sash as accent with cross muntins. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 3.55 m, total 7.36 m.
Eave 3.55 photo proportion/ridge 7.36; Overture ML 4.93m between, flagged. Chimney to ~7.9.

## Anchor

GERS `801b8780-26bf-4451-88e1-3887dd6d0ac0`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.0431053, 46.5930549 (`models/model-anchors.json`),
never the NRHP locator point. Local frame u at 1° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: north front-gable mass, south side-gabled mass, west hipped kitchen bay, ell notch for porch.
2. **Iteration 2** (`iteration-2.png`): Openings/features: ribbon of three north-bay windows, upper gable window, shed porch in ell + entry with sidelights, dormer, south/west windows.
3. **Iteration 3** (`iteration-3.png`): Refinement: wide boxed-eave bands, porch half-wall/posts, chimney, breakfast-nook extension, foundation band.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- Diamond-light pattern approximated by cross muntins, no diamond geometry.
- Separate historic garage excluded.
- Breakfast-nook/back-porch extents inferred from text/photos.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.
