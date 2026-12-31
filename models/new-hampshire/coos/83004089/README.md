---
nrhp_ref: 83004089
name: Stark Union Church
state: new-hampshire
county: coos
city: Stark
address: NH 110
gers_id: 667d5b06-e96e-42ef-af5e-02d0d07040de
overture_version: 4
status: finished
lon: -71.4075675
lat: 44.6009055
eave_height_m: 4.3
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004089.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004089.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004089
sculpt: sculpt.py
anchor:
  lon: -71.4075675
  lat: 44.6009055
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000019fed30d14da51c02ec896e5eb4c46408466d7bd15da51c07b319413ed4c4640b3b6291e17da51c05fb4c70be94c4640484e266e15da51c0124bcadde74c464019fed30d14da51c02ec896e5eb4c4640
  bbox:
  - -71.407661
  - 44.600826
  - -71.407474
  - 44.600985
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 62cf5d5f-4370-4086-85ad-2a82b2210c73
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004089 — Stark Union Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (finalize sets); awaiting independent judge. No judge scores claimed.
Identity: assumptive identity_held (29.4m, size/orientation/road convergence).

## Evidence (Section 7 read; Photos PDF viewed)

1853 Stark Union Church: 1-story clapboard on split granite, long elevation borders NH110, main 36ft wide x46ft deep +9ft apse, south gable front central 12/12 window flanked by 2 doorways, low pediment lintels, side elevations 3 bays 12/12 windows, panelled pilaster cornerboards Greek Revival, 2-stage square tower above entrance with arched belfry, pilaster strips, crenellation between pointed pinnacles both stages, partial chimney behind tower. Southwest/front photo viewed (road along long side).

## Match decision

REJECT top 4017fa0b Stark Town Hall 115.8m and ac8b63f4 Stark Village Inn 35.5m NW. Chosen 667d5b06 dist29.4m area139.6, 9.1x15.1m unnamed ML rectangle south of NRHP point, long axis NE-SW paralleling NH110, south gable end, size near 36x55ft incl apse (ML shrink), latitude matches published church lat. 25-50m WITH size/orientation/road convergence; assumptive identity_held.
Chosen GERS `667d5b06-e96e-42ef-af5e-02d0d07040de` v4, score 10.6, dist 29.4 m,
area 139.6 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.407567500, 44.600905500), never the NRHP point
(-71.40776890699993, 44.60121140700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -26°,
   9.1×15.1 m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/pinnacles as
   documented; lettering not modelled.

Heights eave 4.3 m / total 11.8 m from nomination form and
photo proportion (see sculpt.py docstring). Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83004089 Stark Union Church
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Assumptive unnamed footprint is ~15% under nomination size (9.1x15.1m vs 36x55ft); confirm identity on the ground/imagery.
footprintProblem: unsure-match

Chosen rectangle's size, NE-SW axis paralleling NH110 and south gable end converge, but it is unnamed and 29.4m from the point — identity held.
One-story clapboard body, apse, two-stage tower with arched belfry and pinnacles at both stages match the roadside photo.
South front central 12/12 window flanked by two doorways and three-bay sides are exact and regular.
Pilaster cornerboards, pediment lintels, chimney behind tower and granite base are present; crenellation is only a cap slab.
