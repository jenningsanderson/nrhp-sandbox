---
nrhp_ref: '05001471'
name: Donovan--Mayer House
state: montana
county: Lewis and Clark
city: Helena
address: 46 S. Howie St.
gers_id: 67ac2a1f-fca9-4085-b434-2cb5f50ad0e1
status: finished
publishable: true
held_reason: null
lon: -112.04459131428573
lat: 46.58728567142857
eave_height_m: 5.02
total_height_m: 5.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001471.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001471.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001471
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.04459131428573
  lat: 46.58728567142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000de37633dda025cc01e3757282d4b47402accd655dc025cc0e304018d2d4b4740d124b1a4dc025cc0f64d50792a4b47403810374cd9025cc0c1de69d7294b4740deb0c80ad9025cc0909614692c4b474061d1634ada025cc06c787aa52c4b4740de37633dda025cc01e3757282d4b4740
  bbox:
  - -112.044717
  - 46.5872144
  - -112.0444972
  - 46.5873276
  index_anchor_offset_m: 2.76
---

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
lon/lat -112.0445913, 46.5872857 (`county index.yaml anchor`),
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

## Judge reviews

# JUDGE — 05001471 Donovan--Mayer House (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 3.5/3/3.5/4/3.5 = 3.50
- Largest fix (stage 4): Tall 2/2 windows added south/north, porch knee wall north edge, front pair proud (stage 4).
- Final scores: 3.5/3.5/3.5/4/3.5 = 3.60
- Verdict: **PASS**
- Footprint: IoU 0.79, coverage 1.00, over 42 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: Gable-front-and-wing stucco, porch in ell w/ pediment/round window, shed rear additions match photo/text.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/05001471 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001471.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001471.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
