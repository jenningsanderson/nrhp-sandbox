---
nrhp_ref: 211
name: Reimer--Smith Oil Station
state: colorado
county: phillips
city: Holyoke
address: 109 S. Campbell Ave
gers_id: 4d6b7ce9-f920-430f-8518-0b769c6259af
overture_version: 1
status: finished
held_reason: null
lon: -102.30062736
lat: 40.58501436
eave_height_m: 3.6
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000323
sculpt: sculpt.py
anchor:
  lon: -102.30062736
  lat: 40.58501436
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000bf148bc3c9359c0c278bc7fe24a444087c43d963e9359c0aa36ee83e24a4440b043eb973e9359c0c927bfa0e04a44403470f6bd3c9359c0e0698d9ce04a44400bf148bc3c9359c0c278bc7fe24a4440
  bbox:
  - -102.3006954
  - 40.5849796
  - -102.300582
  - 40.5850377
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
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

# 00000323 — Reimer--Smith Oil Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; none; canopy footprint. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1-story woodframe oil station pressed-steel brick-pattern siding green/cream, plan 16x29ft office 16x14ft, hipped standing-seam roof extends over pump driveway on 2 square columns, paneled door flanked 18/1 windows, brick chimney. Photo1 viewed: canopy+pumps. REJECT Phillips County Museum candidate.

## Match decision

Chosen GERS `4d6b7ce9-f920-430f-8518-0b769c6259af` v1, candidate #0, score 36.3, dist 3.7 m,
area 61.2 m², name None, sources ['OpenStreetMap'], evidence ['dist 3.7m'].
Footprint problem: none; canopy footprint.
Anchor = footprint ring vertex-mean (-102.30062736, 40.58501436), never the NRHP point [-102.30068293899996, 40.58507095900006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.8×4.9 m block on footprint axes (u at 179.6°,
   front at +v), hip roof, eave 3.6 m / total 5.0 m.
2. Openings/features: 3 front bays, 1 floor(s), rect windows, central door;
   features: canopy,chimney.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.85, 0.82, 0.72, 1] roof [0.25, 0.45, 0.35, 1],
   texture pressed steel. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 00000323 Reimer--Smith Oil Station

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 4, openings/bays 3.5, features 3.5, materials/color 4, footprint fit 3.5 (mean 3.70)
Verdict: PASS (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: pumps and pressed-steel brick-pattern siding not modelled; hipped roof extending over driveway on columns and green/cream palette match
footprintProblem: none
