---
nrhp_ref: 84000864
name: Harris, W. C., House
state: colorado
county: logan
city: Sterling
address: 102 Taylor St.
gers_id: bc3d3030-e60a-4e47-9fc8-b766bb784b71
overture_version: 4
status: finished
held_reason: null
lon: -103.21092322
lat: 40.619034240000005
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000864.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000864.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000864
sculpt: sculpt.py
anchor:
  lon: -103.21092322
  lat: 40.619034240000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007e552e547ecd59c058bca2a53c4f4440ee04a0f680cd59c0c2dceee53e4f44407ceafdeb81cd59c0a026e9503c4f44400c3b8c497fcd59c0a146c60f3a4f44407e552e547ecd59c058bca2a53c4f4440
  bbox:
  - -103.2110548
  - 40.6189594
  - -103.2108355
  - 40.619107
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000864 — Harris, W. C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

2.5-story Foursquare buff common-bond brick red sandstone foundation, pyramidal asphalt roof gabled dormer each elevation Palladian front dormer, wide soffit entablature, stone lintels/sills, wraparound porch square brick piers. Photo1 viewed.

## Match decision

Chosen GERS `bc3d3030-e60a-4e47-9fc8-b766bb784b71` v4, candidate #0, score 34.8, dist 5.2 m,
area 156.9 m², name None, sources ['Microsoft ML Buildings'], evidence ['dist 5.2m'].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-103.21092322, 40.619034240000005), never the NRHP point [-103.21111415799999, 40.619016266000074].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.7×10.1 m block on footprint axes (u at 151.0°,
   front at +v), hip roof, eave 7.4 m / total 10.2 m.
2. Openings/features: 3 front bays, 2 floor(s), rect windows, central door;
   features: porch,dormers,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.78, 0.65, 0.45, 1] roof [0.35, 0.3, 0.28, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 84000864 Harris, W. C., House

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 4, openings/bays 3, features 3.5, materials/color 3.5, footprint fit 3.5 (mean 3.50)
Verdict: PASS (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: Palladian front dormer and dormers on each elevation simplified, porch piers thin; pyramidal-roof Foursquare massing/porch match
footprintProblem: none
