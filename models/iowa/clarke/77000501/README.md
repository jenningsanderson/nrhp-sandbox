---
nrhp_ref: '77000501'
name: Dickinson Webster House
state: iowa
county: Clarke
city: Osceola
address: 609 W. Jefferson St.
gers_id: 16aeb303-7ff2-43c0-b312-e531c5c548f2
status: finished
held_reason: null
lon: -93.77408551666667
lat: 41.0338494
eave_height_m: 3.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000501.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000501.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000501
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W2-6 stage-3; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.77408551666667
  lat: 41.0338494
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12.json (hidden_files/iowa-2026-12-31)
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000007000000726836348a7157c051ffb4ac568444407d6cdcac8b7157c033b8f7ba568444402a858abb8b7157c058b4ef4053844440428875f4897157c023fd512f538444407e2df9e9897157c03348669a558444402486d3388a7157c08746c19d55844440726836348a7157c051ffb4ac56844440
publishable: true
---

# 77000501 - Dickinson Webster House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
evidence. No generic generator, no photo textures, regular strip-built
windows (no bowtie/X), wall material carries baseColorFactor. Index/county
README are the coordinator's; not touched here. Status: **PASS — independent judge W2-6, mean 3.50**. Text+Photos digitized and read/viewed; Mapillary not needed. NPS cache-first in iowa-2026-12-31/nps-cache,
sequential paced fetch, no 429.

## Evidence (nomination Section 7 read; photos viewed where digitized)

ca.1860 diminutive 16x26 ft frame house, 1.5 stories, steep gable roof, porch across south front (4 round unfluted columns, Roman capitals, shed roof, gable-end ventilation door above), smaller east porch (2 square columns), one-story rear summer-kitchen ell with lower gable, stone foundation, symmetrical south/east facades with central doors (sidelights, 4-light transoms) between 6/6 sash, two brick ridge chimneys, scalloped millwork with trefoil pendants at eaves/gables, pedimented lintels.

## Match decision / footprintProblem

REASSIGNED: index candidates around 41.03667,-93.76755 rejected - that point is ~640 m NE of 609 W Jefferson (41.03389,-93.77417). 16aeb303 (9.3x12.0 m, isolated) there converges on main block + south/east porches + rear ell, inflated by ML outline. Coordinator must update index GERS. footprintProblem too-big. footprint_problem: too-big (single INDEX_SCHEMA vocabulary value).

## Stages

1. Massing: footprint-locked volumes, roof forms, porches/bays/cupola as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination counts, regular rectangles/arches.
3. Materials/refinement: bands/cornices/brackets, coursing/clapboard lines, signs, foundation. Candidate = stage 3, held pending independent judge.

## Palette / heights

1.5 stories, steep gable roof to 6.4 m, south and east porches, rear ell. Wall [0.88, 0.85, 0.78, 1], roof [0.34, 0.32, 0.3, 1], accent [0.18, 0.24, 0.3, 1] (clapboard texture). Eave 3.5 m, total 6.4 m (nomination dimensions where given, else photo proportion).

## Gaps

- Placement within inflated ML outline estimated; scalloped millwork simplified.

## Independent judge (W2-6)

Independent judge (did not sculpt), 2026-12-31, stage 3: massing/roof 4.0, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0, mean 3.50 — **PASS**, status `finished`, footprint_problem `too-big`. Full critique/fixes in `JUDGE.md` (package-only, not committed). Evidence: nomination Text+Photos from nps-cache (Section 7 read, photos viewed).
