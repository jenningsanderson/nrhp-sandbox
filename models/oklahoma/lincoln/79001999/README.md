---
nrhp_ref: '79001999'
name: Stroud Trading Company Building
state: oklahoma
county: lincoln
city: Stroud
address: Main St. and 2nd Ave.
gers_id: 0478d89d-e27e-40a9-afdf-9358565acdef
overture_version: 1
status: finished
held_reason: null
lon: -96.6553113
lat: 35.7492944
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001999.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001999.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001999
sculpt: sculpt.py
anchor:
  lon: -96.6553113
  lat: 35.7492944
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009cc7bce9f12958c02d1e83baeddf4140787b1002f22958c00e6cf019e4df4140e551e053ef2958c044f57b07e4df4140099e8c3bef2958c063a70ea8eddf41409cc7bce9f12958c02d1e83baeddf4140
  bbox:
  - -96.655396
  - 35.7491464
  - -96.6552266
  - 35.7494424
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

# 79001999 — Stroud Trading Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1901 two-story red brick Stroud Trading Co, sandstone trim, Romanesque/false-front, decorative entablature/parapet, Masonic emblem on east wall, seven tall upper windows front, altered storefront with awning (photos).

## Match decision

Chosen GERS `0478d89d-e27e-40a9-afdf-9358565acdef` v1. score 90.0 dist 0.0m. Overture height None.
Anchor = footprint ring vertex-mean (-96.65531130, 35.74929440), never the NRHP point
(-96.65529573799995, 35.74937845200003).
Frame u at 0.0deg, model rect u -7.65..7.65 v -16.36..16.36, front N.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 7.6 m / total 8.6 m.
2. Openings/features: 7 front bays, 6 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.58, 0.32, 0.26, 1] ROOF [0.4, 0.38, 0.36, 1] ACCENT [0.78, 0.7, 0.58, 1] texture brick.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 79001999 Stroud Trading Company Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1901 two-story red brick Stroud Trading Co, sandstone trim, Romanesque/false-front, decorative entablature/parapet, Masonic emblem on east wall, seven tall upper windows front, altered storefront with awning (photos). Model: 1. Massing: footprint-rooted block, flat roof, eave 7.6 m / total 8.6 m. 2. Openings/features: 7 front bays, 6 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.58, 0.32, 0.26, 1] ROOF [0.4, 0.38, 0.36, 1 Match: Chosen GERS `0478d89d-e27e-40a9-afdf-9358565acdef` v1. score 90.0 dist 0.0m. Overture height None. Anchor = footprint ring vertex-mean (-96.65531130, 35.74929440), never the NRHP point (-96.65529573799995, 35.74937845200003). Frame u at 0.0deg, model rect u -7.65..7.65 v -16.36..16.36, front N. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (40 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
