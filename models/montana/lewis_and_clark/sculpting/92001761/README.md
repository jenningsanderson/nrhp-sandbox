# 92001761 — Porter Flats Apartments (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/92001761.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "three-story building with common red brick veneer ... coursed stone foundation ... full daylight basement"
- "hipped roof, with gables that project over two matched octagonal bays"
- "central entry recessed between the octagonal bays ... wooden balconies are located on the second and third levels above the entry porch"
- "windows on the front face of each octagonal bay are paired ... segmental arches with drip moldings"
- "wide eaves with regularly-placed brackets"
- "Three windows on each floor are set in each side ... 1-over-1 sash"
- "addition to the back facade is sided with tin, impressed with a brick design"
- "back porch with a shed roof ... supported with chamfered columns"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/92001761 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001761.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001761.pdf

## Materials / palette

Red brick veneer (brick texture), coursed stone foundation (trim band; writer palette has no stone material), ribbed metal hipped roof (grey), dark sash. Trim cream in glTF; index notes trim painted blue 1989-91 — gap. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 10.3 m, total 12.3 m.
Eave 10.3/ridge 12.3 from 3 stories+daylight basement (index); Overture ML 5.32m rejected, flagged.

## Anchor

GERS `4a76ff1a-51a6-43da-aa6a-9f4aabcab71f`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.0344806, 46.5875554 (`models/model-anchors.json`),
never the NRHP locator point. Local frame u at -27.7° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: main block + side/rear wing from footprint notch, daylight-basement band, two octagonal bay prisms proud of front, hipped roof + projecting bay gables.
2. **Iteration 2** (`iteration-2.png`): Openings/features: paired arched bay windows on 3 floors, recessed central entry + steps, stacked balcony slabs/columns, 3-per-floor side windows, rear addition windows and back porch.
3. **Iteration 3** (`iteration-3.png`): Refinement: balcony rails, eave brackets, drip-molding arch keystones, basement arched windows, vent pipes, porch columns.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- Garages (separate footprints) excluded.
- Historic vergeboard/finials/chimneys removed by nomination era, not modeled; vent pipes only.
- Trim colour cream (writer-fixed) vs blue in text.
- Rear addition extent follows footprint notch; interior apartment doors not modeled.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.
