---
nrhp_ref: '83002104'
name: Miller-Jackson Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 121 E. California Ave.
gers_id: 3a5c8b5a-523a-4132-81e9-16112666c629
overture_version: 2
status: finished
held_reason: null
lon: -97.51001918
lat: 35.46561616
eave_height_m: 12
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002104.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002104.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002104
sculpt: sculpt.py
anchor:
  lon: -97.51001918
  lat: 35.46561616
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000465964e0a56058c0722c94f194bb4140cba54cc5a16058c0f5ae8bec94bb4140309c6b98a16058c08a77dbe09fbb4140f315eea6a56058c0a2b9a9dc9fbb4140465964e0a56058c0722c94f194bb4140
  bbox:
  - -97.5101243
  - 35.4654823
  - -97.509863
  - 35.4658166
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

# 83002104 — Miller-Jackson Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Three-story red-brick Miller-Jackson in three sections, asymmetrical south facade, central five bays plus east/west additions, ground basement vents/large casements/central door, pilasters ground to roof, floors 2-3 two double-sash per bay, large MILLER JACKSON graphic sign between floors, corbelled/dentil roofline.

## Match decision

Chosen GERS `3a5c8b5a-523a-4132-81e9-16112666c629` v2, score 54.2, dist 10.8 m,
area 833.2 m², candidate name 'Miller Jackson Building', sources ['OpenStreetMap'].
Rejected point-in Hooters segment east; chose named Miller Jackson footprint 10.8 m west, score 54.2.
Anchor = footprint ring vertex-mean (-97.51001918, 35.46561616), never the NRHP point
(-97.50974882999998, 35.46565786600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.7×37.0 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 10 front bays, 7 side bays, 3 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,signband); sign lettering not modelled.

Heights eave 12 m / total 12.8 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 83002104 Miller-Jackson Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Three-story red-brick Miller-Jackson in three sections, asymmetrical south facade, central five bays plus east/west additions, ground basement vents/large casements/central door, pilasters ground to roof, floors 2-3 two double-sash per bay, large MILLER JACKSON graphic sign between floors, corbelled/dentil roofline. Model: 1. Massing: footprint-rooted 23.7×37.0 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 10 front bays, 7 side bays, 3 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,signband); sign lettering not modelled. Match: score 54.2, dist 10.8 m, area 833.2 m², candidate name 'Miller Jackson Building', sources ['OpenStreetMap']. Rejected point-in Hooters segment east; chose named Miller Jackson footprint 10.8 m west, score 54.2. Anchor = footprint ring vertex-mean (-97.51001918, 35.46561616), never the NRHP point (-9 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
