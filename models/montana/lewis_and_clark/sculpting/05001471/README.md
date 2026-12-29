# 05001471 — Donovan--Mayer House (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/05001471.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "1200 square-foot wood-frame, stuccoed house"
- "gable-front and wing type building, with an open porch within the ell"
- "front-gable bay extends across the south side of the building"
- "Shed-roofed additions extend from the rear (west) elevations"
- "windows throughout the home are tall, wood-frame, two-over-two light, double-hung"
- "Decorative picket shutters are located on the south side of the south window and north side of the north window"
- "Five wooden steps lead to the south side of the porch"
- "knee wall defines the east side of the porch"
- "round, wood window frame surrounding a square, four-light window"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/05001471 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001471.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001471.pdf

## Materials / palette

Stuccoed wood frame (plain cream), asphalt-shingle intersecting gables, stone/concrete foundation band. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 3.05 m, total 5.35 m.
Eave 3.05/ridge 5.35 one-story form (index materials); Overture ML 5.02m between eave/ridge, flagged.

## Anchor

GERS `67ac2a1f-fca9-4085-b434-2cb5f50ad0e1`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.0445913, 46.5872857 (`models/model-anchors.json`),
never the NRHP locator point. Local frame u at -7.8° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: south front-gable mass, north side-gable wing + parallel rear gable, lower mid wing, ell notch left open for porch.
2. **Iteration 2** (`iteration-2.png`): Openings/features: two tall east front windows, porch shed roof/columns/knee wall/steps, round porch window, door+window sheltered, south/rear windows.
3. **Iteration 3** (`iteration-3.png`): Refinement: picket shutters on outer sides, porch pediment, chimney at ridge junction, foundation band, rear shed doors/windows.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- Garage/sheds/fence contributing but separate, not modeled.
- Porch pediment/column turning simplified.
- Rear shed addition extents from footprint/text, approximate.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.
