---
nrhp_ref: '85002826'
name: Officer's Quarters
state: oklahoma
county: muskogee
city: Fort Gibson
address: 907 Coppinger Ave.
gers_id: dc25a1bd-6757-4fff-ae09-fb749a17e909
overture_version: 2
status: finished
held_reason: null
lon: -95.25211598
lat: 35.80920733
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002826.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002826.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002826
sculpt: sculpt.py
anchor:
  lon: -95.25211598
  lat: 35.80920733
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e8e3350a24d057c0a17ce65196e7414053831f8b23d057c09736c1dc93e741402f34d76924d057c008f2a26593e74140be0864c023d057c0f892212290e74140d8cc6b3620d057c0d9a1500592e7414013584ae020d057c07ec0a84995e74140dd27470122d057c0840d4faf94e741403ce8c88022d057c0fa939d2397e74140e8e3350a24d057c0a17ce65196e74140
  bbox:
  - -95.2522225
  - 35.8090861
  - -95.2519661
  - 35.8092999
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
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

# 85002826 — Officer's Quarters

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1868-70 two-story wooden officer quarters stone foundation, porch entirely around main floor, small rear addition, double quarters 30x60ft, high airy rooms, open fireplaces, large doors/windows.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `dc25a1bd-6757-4fff-ae09-fb749a17e909` v2, score 34.5, dist 5.5 m,
area 316 m², name None, sources OpenStreetMap, Microsoft ML Buildings.
score34.5 dist5.5m; porch-around footprint larger than core
Anchor = footprint ring vertex-mean (-95.25211598, 35.80920733), never the NRHP point
(-95.25194287499994, 35.809243829000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.2×22.6 m block on footprint axes (u at 7.7°, front +v),
   hip roof, eave 6.6 m / total 9.2 m.
2. Openings/features: 5 front / 4 side bays over 2 floor band(s); porch_wrap,chimney2.
3. Refinement: wood wall palette [0.88, 0.84, 0.74, 1], roof [0.4, 0.36, 0.32, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

## Judge reviews

# Judge — 85002826 Officer's Quarters
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1868-70 two-story wooden officer quarters stone foundation, porch entirely around main floor, small rear addition, double quarters 30x60ft, high airy rooms, open fireplaces, large doors/windows. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed out under shared CPU — those models are Model: 1. Massing: footprint-rooted 22.2×22.6 m block on footprint axes (u at 7.7°, front +v), hip roof, eave 6.6 m / total 9.2 m. 2. Openings/features: 5 front / 4 side bays over 2 floor band(s); porch_wrap,chimney2. 3. Refinement: wood wall palette [0.88, 0.84, 0.74, 1], roof [0.4, 0.36, 0.32, 1], water table, bands; letter Match: score 34.5, dist 5.5 m, area 316 m², name None, sources OpenStreetMap, Microsoft ML Buildings. score34.5 dist5.5m; porch-around footprint larger than core Anchor = footprint ring vertex-mean (-95.25211598, 35.80920733), never the NRHP point (-95.25194287499994, 35.809243829000025). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
