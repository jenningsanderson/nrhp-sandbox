---
nrhp_ref: '82003690'
name: Robb, Andrew W., House
state: oklahoma
county: muskogee
city: Muskogee
address: 1321 Boston
gers_id: a867f573-e8da-4d51-ad3c-d6baff85182d
overture_version: 4
status: finished
held_reason: null
lon: -95.38535638
lat: 35.74536385
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003690.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003690.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003690
sculpt: sculpt.py
anchor:
  lon: -95.38535638
  lat: 35.74536385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bcdfb254a8d857c0e23323cd69df414044bd851aaad857c023371ec76adf414037c71407abd857c0012b2c5d66df4140e589d640a9d857c0c027316365df4140bcdfb254a8d857c0e23323cd69df4140
  bbox:
  - -95.3854387
  - 35.7452816
  - -95.3852741
  - 35.7454461
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003690 — Robb, Andrew W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1905 two-story brick Victorian, basement+floored attic, ~40x40ft, balustraded wrap-around front porch, plain back porch, single dormer, two brick chimneys, leaded/stained glass.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `a867f573-e8da-4d51-ad3c-d6baff85182d` v4, score 39.6, dist 0.4 m,
area 162 m², name None, sources Microsoft ML Buildings.
Meets brief score/margin rule.
Anchor = footprint ring vertex-mean (-95.38535638, 35.74536385), never the NRHP point
(-95.38538724399996, 35.745446224000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.3×15.8 m block on footprint axes (u at 161.3°, front +v),
   hip roof, eave 6.6 m / total 9.4 m.
2. Openings/features: 4 front / 4 side bays over 2 floor band(s); porch_wrap,dormer,chimney2.
3. Refinement: brick wall palette [0.55, 0.3, 0.24, 1], roof [0.36, 0.32, 0.3, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

## Judge reviews

# Judge — 82003690 Robb, Andrew W., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1905 two-story brick Victorian, basement+floored attic, ~40x40ft, balustraded wrap-around front porch, plain back porch, single dormer, two brick chimneys, leaded/stained glass. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed out under shared CPU — those models are text-dominant an Model: 1. Massing: footprint-rooted 10.3×15.8 m block on footprint axes (u at 161.3°, front +v), hip roof, eave 6.6 m / total 9.4 m. 2. Openings/features: 4 front / 4 side bays over 2 floor band(s); porch_wrap,dormer,chimney2. 3. Refinement: brick wall palette [0.55, 0.3, 0.24, 1], roof [0.36, 0.32, 0.3, 1], water table, band Match: score 39.6, dist 0.4 m, area 162 m², name None, sources Microsoft ML Buildings. Meets brief score/margin rule. Anchor = footprint ring vertex-mean (-95.38535638, 35.74536385), never the NRHP point (-95.38538724399996, 35.745446224000034). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
