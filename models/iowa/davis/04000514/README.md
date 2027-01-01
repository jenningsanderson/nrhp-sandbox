---
nrhp_ref: '04000514'
name: West Grove United Methodist Church
state: iowa
county: Davis
city: West Grove
address: 21944 Echo Ave.
gers_id: 08b5826c-ac2e-4d20-8a63-c7a33165da46
status: finished
held_reason: null
footprint_problem: none
lon: -92.55692287
lat: 40.72584675
eave_height_m: 5.4
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000514.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000514.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000514
quality:
  verdict: PASS
  mean: 3.70
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 4.0, footprint_fit: 3.5}
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.55692287
  lat: 40.72584675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000090000008e226b0da52357c0bff04a92e75c444076e09c11a52357c0b476db85e65c4440b360e28fa22357c0137f1475e65c4440fa264d83a22357c08e041a6cea5c4440056d72f8a42357c02ffce07cea5c4440ed2aa4fca42357c00569c6a2e95c4440b7b585e7a52357c0d6e429abe95c44408731e9efa52357c08f6cae9ae75c44408e226b0da52357c0bff04a92e75c4440
  bbox: [-92.557003, 40.725783, -92.556794, 40.725906]
publishable: true
---

# 04000514 - West Grove United Methodist Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, FOOTPRINTS with gersId/version/outline,
anchor = footprint ring vertex-mean). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here (only this building directory).
Status: **held pending independent judge** — no judge scores yet, none fabricated.
Nomination Text+Photos PDFs digitized, read/viewed (NPS pdfhost, paced fetch,
cache in iowa-2026-12-31/nps-cache); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1904 (1903 construction) one-story white wood-frame Gothic Revival church, weatherboard, shingled gable roof, two-story Gothic bell tower with round stained-glass windows south+west, four louvered openings, copper cross on spire, 18 stained-glass windows (15 Gothic-arched, centre north/south larger 44x148in, flanking 34x106in), altar outset middle of east wall, canopy awning over double entry doors, concrete-block basement above ground. Photo: south gable side three lancets centre tall, tower west with round window, louvered spire dormer, cross, east altar projection.

## Match decision / footprintProblem

Index candidate 08b5826c (score 15.4, dist 24.6m assumptive, 205m2, 17.7x13.5m) shape verifies identity: west tower protrusion + main rectangular nave/overflow block matching text/photo: footprintProblem none, anchor unverified.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced above.
2. Openings/features: regular doors/windows/arches at nomination/photo counts.
3. Materials/refinement: foundation/bands/cornice/trim, palette below. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.93, 0.92, 0.89, 1], roof [0.3, 0.28, 0.27, 1], accent [0.3, 0.38, 0.48, 1], texture clapboard.
Eave 5.4 m, total 14.8 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Overflow-room north-west subdivision regularised; ramp not modelled; stained-glass colour token blue-grey.
- Independent judge still owed; regression/detail pass to be done by judge against nomination/photos.
