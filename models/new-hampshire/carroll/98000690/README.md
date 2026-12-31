---
nrhp_ref: 98000690
name: Libby Museum
state: new-hampshire
county: carroll
city: Wolfeboro
address: Jct. of 109N and Lang Pond Rd.
gers_id: 37eec5be-8eaa-4192-b6f4-9ca240d565a1
overture_version: 4
status: finished
lon: -71.2584806
lat: 43.6143312
eave_height_m: 6.1
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000690.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000690.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000690
sculpt: sculpt.py
anchor:
  lon: -71.2584806
  lat: 43.6143312
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007ced3e6c8ed051c0f8b880e1a6ce4540f80b87ef8ed051c0a15115aea2ce4540350296018cd051c07ef1fbeda1ce4540ac91b8228cd051c01f7931dea0ce4540969dd9098ad051c05b7d7555a0ce45405aca43f089d051c08a157f25a1ce454073b9c15087d051c05bab8779a0ce4540bbdeecc586d051c04c33ddeba4ce45407ced3e6c8ed051c0f8b880e1a6ce4540
  bbox:
  - -71.2587241
  - 43.614268
  - -71.2582259
  - 43.6144678
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8e4cb58c-b398-451e-819e-f6673c7b709e
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000690 — Libby Museum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1912 single-story museum approx 120x40ft, cement foundation, stucco walls to ~20ft roof line, 30 tall 6'6x4'4 translucent windows (10 front,12 back,4 each side), one-bay gable portico south front on 24x12ft slab posts, hip roof asphalt (once Spanish tile), dentil cornice in photo. Photo 1 viewed (SE).

## Match decision

Chosen 37eec5be score90 point-in-footprint 598.2m2 38.2m long with S portico notch; confident.
Chosen GERS `37eec5be-8eaa-4192-b6f4-9ca240d565a1` v4, score 90.0, dist 0.0 m,
area 598.2 m², sources OpenStreetMap, Microsoft ML Buildings. Identity: confident.
Anchor = footprint ring vertex-mean (-71.2584806, 43.6143312), never the NRHP point
(-71.25838939899995, 43.61438724100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -10.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, signs as
   documented; lettering not modelled.

Heights eave 6.1 m / total 8.8 m. Eave 6.1m = 20ft wall in nomination; hip ridge 8.8m photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 98000690 Libby Museum
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Restore 10 front windows and slab-post portico (now 8 windows, 2 columns)
footprintProblem: none
120x40ft stucco museum, 20ft walls, hip roof, tall windows 12 back/4 sides and south portico match nomination.
Front windows skip center bays (8 vs documented 10); portico posts are round columns, not 24x12ft slab posts.
Dentil cornice band present; point-in-footprint identity confident.
