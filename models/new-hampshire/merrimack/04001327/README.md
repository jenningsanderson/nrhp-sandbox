---
nrhp_ref: 1049303
name: Allenstown Meeting House
state: new-hampshire
county: merrimack
city: Allenstown
address: Deerfield Rd.
gers_id: 71610d58-8894-4b8a-89f9-905685a13780
overture_version: 2
status: finished
lon: -71.38106
lat: 43.1605871
eave_height_m: 3.35
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001327
sculpt: sculpt.py
anchor:
  lon: -71.38106
  lat: 43.1605871
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004b8d751662d851c05f6a3af18b9445401635988661d851c06fc9bb348f944540de5a817c64d851c0e07e654a9094454014b35e0c65d851c064dfba078d9445404b8d751662d851c05f6a3af18b944540
  bbox:
  - -71.3811675
  - 43.1605207
  - -71.3809525
  - 43.1606534
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 5.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 82f003b5-58c0-47ff-8a6a-9da2d04a24b0
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001327 — Allenstown Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.
Identity: confident (name+distance).

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1815 meeting house, one-story gable-roofed frame on split granite underpinning, 42'8in wide x 35'7in deep, eleven-foot posts, clapboard walls, asphalt shingle roof, single four-panel centre door south facade facing Deerfield Rd, five-bay facade two windows each side of door, three windows each end, five rear north windows centre pulpit window slightly elevated, board-and-batten shutters. Photo viewed (south front + east gable end, shuttered openings, no tower).

## Match decision

Chosen GERS `71610d58-8894-4b8a-89f9-905685a13780` v2, score 62.8, dist 0.3 m,
area 170.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Confident: top 71610d58 'Old Allenstown Meeting House' score62.8 dist0.3m name-sim0.92, 170.1m2 15.1x11.4m vs nomination 13.0x10.85m.
Anchor = footprint ring vertex-mean (-71.3810600, 43.1605871), never the NRHP point
(-71.38098132199997, 43.160525205000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at -14.0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/sign/semaphore as documented; lettering not modelled.

Heights eave 3.35 m / total 6.2 m. Eave 3.35m = eleven-foot posts; ridge 6.2m from gable pitch in photo.
Unseen elevations follow the documented rhythm; merged-footprint subdivisions
and assumptive identity are flagged above. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 04001327 Allenstown Meeting House
Judge agent: separate judge (session 0495193e-2956-499a-8070-784d2540f5b3)
Scores: M/O/F/Mat/FP = 4/5/4/4/3 = 4.00
Final scores: 4/5/4/4/3 = 4.00
Verdict: PASS
Largest discrepancy: Footprint block 15.1x11.4m exceeds nomination 42'8x35'7in; shrink toward documented dims or justify Overture oversize.
footprintProblem: too-big
One-story gable meeting house, no tower, eleven-foot eave and granite underpinning match text/photo.
Opening counts exact: five-bay south with centre door, three each end, five rear with elevated pulpit window.
Board shutters modelled on front only; white clapboard/dark asphalt palette correct. Identity confident by name+0.3m.
