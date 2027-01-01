---
nrhp_ref: '84003118'
name: First Presbyterian Church of Chandler
state: oklahoma
county: lincoln
city: Chandler
address: 8th and Blaine Sts.
gers_id: 8b6bde13-98b5-4844-9003-4c892b9bd3de
overture_version: 4
status: finished
held_reason: null
lon: -96.88311798
lat: 35.70281665
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003118
sculpt: sculpt.py
anchor:
  lon: -96.88311798
  lat: 35.70281665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a9e9c42f863858c0cb45216ef3d94140fef0f3df833858c0bf0d315ef3d941407b57f3d2833858c0c88f9d5cf8d941405cf05822863858c0d4c78d6cf8d94140a9e9c42f863858c0cb45216ef3d94140
  bbox:
  - -96.8831901
  - 35.7027395
  - -96.8830459
  - 35.7028938
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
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

# 84003118 — First Presbyterian Church of Chandler

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1894 one-story Carpenter Gothic First Presbyterian, clapboard, central N/S gable intersecting E/W gable, bell tower SE corner of axes with pyramidal roof, south double door pointed-arch transom, paired tall pointed-arch stained glass, stooped porch steps (photo).

## Match decision

Chosen GERS `8b6bde13-98b5-4844-9003-4c892b9bd3de` v4. score 90.0 dist 0.0m. Overture height 5.316648483276367.
Anchor = footprint ring vertex-mean (-96.88311798, 35.70281665), never the NRHP point
(-96.88305165599996, 35.702758166000024).
Frame u at 0.0deg, model rect u -6.5..6.5 v -8.5..8.5, front S.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, gable_v roof, eave 4.6 m / total 8.2 m.
2. Openings/features: 3 front bays, 3 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.9, 0.87, 0.8, 1] ROOF [0.36, 0.34, 0.32, 1] ACCENT [0.35, 0.42, 0.55, 1] texture clapboard.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84003118 First Presbyterian Church of Chandler
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: documented porch, tower absent/weak in sculpt.py
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1894 one-story Carpenter Gothic First Presbyterian, clapboard, central N/S gable intersecting E/W gable, bell tower SE corner of axes with pyramidal roof, south double door pointed-arch transom, paired tall pointed-arch stained glass, stooped porch steps (photo). Model: 1. Massing: footprint-rooted block, gable_v roof, eave 4.6 m / total 8.2 m. 2. Openings/features: 3 front bays, 3 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.9, 0.87, 0.8, 1] ROOF [0.36, 0.34, 0.32, Match: Chosen GERS `8b6bde13-98b5-4844-9003-4c892b9bd3de` v4. score 90.0 dist 0.0m. Overture height 5.316648483276367. Anchor = footprint ring vertex-mean (-96.88311798, 35.70281665), never the NRHP point (-96.88305165599996, 35.702758166000024). Frame u at 0.0deg, model rect u -6.5..6.5 v -8.5..8.5, front Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (14 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
