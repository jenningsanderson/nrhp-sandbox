---
nrhp_ref: '82004854'
name: Cain's Coffee Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1 12th St., NW
gers_id: 340ac4ab-6e22-49ec-9138-d5ed988f1bf5
overture_version: 2
status: finished
held_reason: null
lon: -97.51245606
lat: 35.48157049
eave_height_m: 19
total_height_m: 20
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004854.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004854.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004854
sculpt: sculpt.py
anchor:
  lon: -97.51245606
  lat: 35.48157049
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000432b4190cd6058c0e7afeb72a5bd4140675d482cce6058c052f01472a5bd41407f9f1628ce6058c0200fd8309ebd41400b11cbc1c76058c01a0ae93a9ebd414052ee3ec7c76058c00f6be0fda7bd4140a34a8391cd6058c0aa2fa6f4a7bd4140432b4190cd6058c0e7afeb72a5bd4140
  bbox:
  - -97.5125838
  - 35.4813901
  - -97.5121922
  - 35.4816892
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 82004854 — Cain's Coffee Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Five-story brick/tile coffee building 120x150 ft plus 1940s lean-to, south front; white glazed tile with diamond blue tiles, seven south sections divided by pilasters rising above roof, end sections layered/setback with grouped windows, middle large 6x12 ft windows. Photo: long industrial sash bands, stepped pilasters.

## Match decision

Chosen GERS `340ac4ab-6e22-49ec-9138-d5ed988f1bf5` v2, score 90.0, dist 0.0 m,
area 1137.5 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Footprint depth less than 150 ft; flagged partial.
Anchor = footprint ring vertex-mean (-97.51245606, 35.48157049), never the NRHP point
(-97.51221115399994, 35.48155594900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.5×33.1 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 7 front bays, 6 side bays, 5 floor(s), rect openings, centred entry.
3. Refinement: documented features (pilasters,sign); sign lettering not modelled.

Heights eave 19 m / total 20 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82004854 Cain's Coffee Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Five-story brick/tile coffee building 120x150 ft plus 1940s lean-to, south front; white glazed tile with diamond blue tiles, seven south sections divided by pilasters rising above roof, end sections layered/setback with grouped windows, middle large 6x12 ft windows. Photo: long industrial sash bands, stepped pilasters. Model: 1. Massing: footprint-rooted 35.5×33.1 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 7 front bays, 6 side bays, 5 floor(s), rect openings, centred entry. 3. Refinement: documented features (pilasters,sign); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 1137.5 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Footprint depth less than 150 ft; flagged partial. Anchor = footprint ring vertex-mean (-97.51245606, 35.48157049), never the NRHP point (-97.51221115399994, 35.48155594900004). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
