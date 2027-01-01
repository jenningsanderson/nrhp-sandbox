---
nrhp_ref: '80001936'
name: Bemidji Carnegie Library
state: minnesota
county: beltrami
city: Bemidji
address: 426 Bemidji Ave.
gers_id: 2a3d2128-8b41-4e3b-85b0-a0a24a810172
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.87932356
lat: 47.47269543
eave_height_m: 5.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001936.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001936.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001936
sculpt: sculpt.py
anchor:
  lon: -94.87932356
  lat: 47.47269543
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000017354ef946b857c070229ffc82bc4740b1ab240d49b857c099a14cfe82bc4740db2ad20e49b857c0609b43087ebc4740766b990c47b857c0371c96067ebc4740ac0b2e0c47b857c0663ed6427fbc4740b9bc83e945b857c0d17eff417fbc474024fdace845b857c0b2a19bfd81bc47408f577b3345b857c01de2c4fc81bc4740fa97a43245b857c0d4cd6a2684bc47404dd5e2f846b857c0698d412784bc474017354ef946b857c070229ffc82bc4740
  bbox:
  - -94.8794591
  - 47.472596
  - -94.8792235
  - 47.472783
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001936 — Bemidji Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

One-story Neo-Classical brown-brick library on high (5 ft) Bedford-limestone basement, low hipped roof, limestone lintels/frieze/tympanum, quoins, recessed Ionic-colonnaded entrance portico reached by short stone stair; photos show pedimented front, paired tall windows flanking entry, two brick chimneys. Footprint includes stepped NE addition, modelled lower.

## Match decision

Chosen GERS `2a3d2128-8b41-4e3b-85b0-a0a24a810172` v1, score 54.8, dist 5.2 m,
area 264.8 m², margin 54.8 over next candidate, sources ['OpenStreetMap'],
evidence ['dist 5.2m', "name-sim 0.80 'Carnegie Library'"]. Anchor = footprint ring vertex-mean
(-94.87932356, 47.47269543), never the NRHP point (-94.87915401999999, 47.472759730000064).
Identity confidence / flags: awaiting judge; stepped addition in footprint approximated.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/signage band as documented; lettering not modelled.

Heights eave 5.6 m / total 7.4 m from nomination form and photo
proportion. Palette wall [0.42, 0.27, 0.2, 1], roof [0.25, 0.25, 0.27, 1], accent/trim [0.78, 0.72, 0.62, 1],
texture brick. Gaps/inference flagged in held_reason and Evidence;
unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 80001936

Scores: 3/3/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: recessed Ionic portico and pediment barely read in render; low hip roof reads as flat slab and paired front windows are not paired as in photo
footprintProblem: none

Section 7/photos: one-story Neo-Classical brown-brick library, high Bedford-limestone basement, low hip roof, limestone frieze/tympanum/quoins, recessed Ionic entrance with stone stair, paired tall windows, two chimneys. Model has basement band, stair, columns, entablature/pediment, chimneys and stepped NE addition, but portico is too shallow/thin against the front wall and roof pitch/proportion is too flat. Openings are regular but window panes show diagonal/X triangulation in render and front rhythm is single windows flanking door rather than clearly paired. Materials brown brick/limestone correct (wall texture ignored by PNG renderer). Footprint score 54.8/5.2m, area plausible for 50x60ft lot; addition approximated. Regression/detail: no invented signage; chimneys correct count, pediment present but under-scaled, window regularity otherwise maintained.

Judge: independent mn19j, cache-mn19 evidence + candidate.gltf render (pipeline/render_gltf_png.py). Pass bar mean>=3.5, none<3, footprint>=3. No sculpt.py edits.
