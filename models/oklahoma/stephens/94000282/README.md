---
nrhp_ref: '94000282'
name: Marlow Armory
state: oklahoma
county: stephens
city: Marlow
address: 702 W. Main St.
gers_id: e0fa3bc7-bd0c-407b-bd6f-68fa574419e3
overture_version: 5
status: finished
held_reason: null
lon: -97.96394632
lat: 34.64728384
eave_height_m: 5.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000282
sculpt: sculpt.py
anchor:
  lon: -97.96394632
  lat: 34.64728384
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d9435612b47d58c0b7d672c2df5241408c61f316b47d58c0dd06b5dfda52414056348c71b47d58c072c68be0da524140c790ad78b47d58c005cd9d4fd352414078f2e9b1ad7d58c064d5d63ed35241400696c8aaad7d58c05a84bde4da524140ca8ee8f9ae7d58c0ae8218e8da52414018714bf5ae7d58c06add06b5df524140d9435612b47d58c0b7d672c2df524140
  bbox:
  - -97.9641401
  - 34.6470717
  - -97.9637248
  - 34.6474536
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000282 — Marlow Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

1935-37 WPA Marlow Armory, one-story 140x125 ft red brick cast-concrete detail, south barrel-roof drill section, flat-roof north admin/garage, stepped entrance bay north, castellated parapet, corner/central pilasters pediment caps, herringbone brick panels over windows, narrow vertical steel multi-light windows, arched entry surround, overhead vehicle doors. Photo viewed: barrel end, stepped entry, garage doors.

## Match decision

Chosen GERS `e0fa3bc7-bd0c-407b-bd6f-68fa574419e3` v5, score 115.0, dist 0.0 m,
area 1439.8 m², sources OpenStreetMap, Microsoft ML Buildings. Score 115 name-sim 1.00 point-in-footprint area 1440 m2; identity confident.
Anchor = footprint ring vertex-mean (-97.96394632, 34.64728384), never the NRHP point
(-97.96393172899997, 34.647168574000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -0.3°,
   u -17.6..20.3 m, v -23.3..18.7 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

Heights eave 5.4 m / total 8.8 m from nomination
description and photo proportion. Palette wall [0.52, 0.27, 0.22, 1] roof [0.36, 0.34, 0.33, 1]
accent [0.86, 0.82, 0.74, 1], texture brick. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 94000282 Marlow Armory
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/3.5/3.5/4.5 = 3.70
Verdict: PASS
Largest discrepancy: stepped north entrance bay, castellated parapet, herringbone panels and overhead vehicle doors are underscaled/sparse in render.
footprintProblem: none
Critique: Named point-in footprint (115, 1440 m2) matches 140x125 ft; barrel-roof drill section plus flat admin/garage, corner/central pilasters and red-brick/cast-concrete palette fit.
Regression/detail check: Narrow windows regular; barrel silhouette correct, no spurious dormers.
