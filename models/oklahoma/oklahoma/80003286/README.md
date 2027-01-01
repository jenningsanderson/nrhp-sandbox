---
nrhp_ref: '80003286'
name: India Temple Shrine Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 621 N. Robinson Ave.
gers_id: 645cbe27-2dd8-42b7-8ffd-987b1830581f
overture_version: 2
status: finished
held_reason: null
lon: -97.51701545
lat: 35.47371207
eave_height_m: 24
total_height_m: 25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003286.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003286.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003286
sculpt: sculpt.py
anchor:
  lon: -97.51701545
  lat: 35.47371207
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000348639411b6158c071fb8adaa2bc41405717015f1b6158c04bf0e1ed9cbc41402e6a9cf20d6158c07589343b9cbc41407c07e4b70d6158c0f7281202a8bc4140da54dd231b6158c0cd8fbfb4a8bc4140348639411b6158c071fb8adaa2bc4140
  bbox:
  - -97.5172956
  - 35.4735178
  - -97.5164623
  - 35.4738985
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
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

# 80003286 — India Temple Shrine Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Six-story neoclassical, 260x140 ft, limestone north/east, red brick south/west, flat roof; east first three levels rectangular windows and projecting 1947 entry, top three recessed windows with Ionic engaged columns and projecting cornice; north auditorium section five stories with sparse windows; plain south/west.

## Match decision

Chosen GERS `645cbe27-2dd8-42b7-8ffd-987b1830581f` v2, score 37.0, dist 3.0 m,
area 2953.6 m², candidate name 'Journal Record Building', sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.51701545, 35.47371207), never the NRHP point
(-97.51643172699994, 35.47380922600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.1×75.5 m block (u at -90°, front at +v), roof form per nomination/photo.
2. Openings/features: 9 front bays, 12 side bays, 6 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,columns,porch,baseband); sign lettering not modelled.

Heights eave 24 m / total 25 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 80003286 India Temple Shrine Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Six-story neoclassical, 260x140 ft, limestone north/east, red brick south/west, flat roof; east first three levels rectangular windows and projecting 1947 entry, top three recessed windows with Ionic engaged columns and projecting cornice; north auditorium section five stories with sparse windows; plain south/west. Model: 1. Massing: footprint-rooted 42.1×75.5 m block (u at -90°, front at +v), roof form per nomination/photo. 2. Openings/features: 9 front bays, 12 side bays, 6 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,columns,porch,baseband); sign lettering not modelled. Match: score 37.0, dist 3.0 m, area 2953.6 m², candidate name 'Journal Record Building', sources ['OpenStreetMap', 'Microsoft ML Buildings']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.51701545, 35.47371207), never the NRHP point (-97.51643172699994, 35.47380 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (14 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
