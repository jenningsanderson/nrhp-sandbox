# 86002931 — Lincoln Lodge (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/86002931.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "two story, gable roofed log building constructed on a concrete foundation"
- "Measuring 32 feet in width and 80 feet in length"
- "Large, peeled unhewn pine and tamarack logs"
- "secured in the corners by overlapping full saddle notches"
- "One 4/4 and seven 6/6 double hung windows ... along the south elevation on both the first and second floors"
- "east gable end has three 6/6 double hung windows on each floor"
- "metal fire escape is attached in the center"
- "north side of the building has an identical fenestration as the south, in addition to a small, wood frame lean-to"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/86002931 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002931.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002931.pdf

## Materials / palette

Peeled pine/tamarack horizontal logs (clapboard texture + log-course bands), concrete foundation, metal-clad steep gable roof, wood-shingle gable ends. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 5.8 m, total 9.9 m.
Eave 5.8/ridge 9.9 by 2 stories+steep roof; Overture ML 3.16m rejected, flagged.

## Anchor

GERS `5f33efd3-2101-4526-b5cb-82cb93c249a6`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.6817498, 46.9562633 (`models/model-anchors.json`),
never the NRHP locator point. Local frame u at 7.4° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: 24.4x9.75m two-story log block (text dims) aligned to footprint south/east edges, steep gable roof, concrete foundation band.
2. **Iteration 2** (`iteration-2.png`): Openings/features: 8 south bays both floors + door bay 5, identical north fenestration + lean-to, east gable 3/floor + upper gable window.
3. **Iteration 3** (`iteration-3.png`): Refinement: horizontal log courses, saddle-notch corner blocks, five gable brackets, east fire-escape platform/rails, stovepipe.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- ca.1960 west addition (non-contributing) and 1922 laundry building not modeled.
- West gable fenestration inferred (addition attached there).
- Door position south bay 5 from photo; text silent.
- Footprint merges other structures; lodge-only form aligned south+east, anchor unverified.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.
