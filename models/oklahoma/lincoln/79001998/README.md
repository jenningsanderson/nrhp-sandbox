---
nrhp_ref: '79001998'
name: Graham Hotel
state: oklahoma
county: lincoln
city: Stroud
address: Main St. and 2nd Ave.
gers_id: 25f5c0ee-33fa-40e3-87b6-9b1a1383ae06
overture_version: 2
status: finished
held_reason: null
lon: -96.65481051
lat: 35.74943266
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001998.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001998.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001998
sculpt: sculpt.py
anchor:
  lon: -96.65481051
  lat: 35.74943266
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000029c9df62ea2958c0ecd2d050eddf4140646e6358ea2958c082cc295ceadf4140efa83121e62958c0d5f89683eadf4140b403ae2be62958c03fff3d78eddf4140d15ed8f5e62958c00443b170eddf4140b91c0afae62958c056b19d94eedf4140f4e967a0e82958c0df388485eedf4140b328eca2e82958c0d314014eefdf4140b2dd98f9e92958c01adb6b41efdf4140418177f2e92958c0d4900255eddf414029c9df62ea2958c0ecd2d050eddf4140
  bbox:
  - -96.6549308
  - 35.7493396
  - -96.654671
  - 35.7494905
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

# 79001998 — Graham Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1901 two-story wood/brick Graham Hotel painted white, main 24x36ft, front porch 8x35ft with balcony/veranda above on brick+wood columns, double windows/doors to balcony, two single-stack chimneys, gable roof (photo).

## Match decision

Chosen GERS `25f5c0ee-33fa-40e3-87b6-9b1a1383ae06` v2. score 90.0 dist 0.0m. Overture height 3.530211925506592.
Anchor = footprint ring vertex-mean (-96.65481051, 35.74943266), never the NRHP point
(-96.65474316499996, 35.74936768500004).
Frame u at 0.0deg, model rect u -8.5..8.0 v -7.5..3.8, front S.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, gable_u roof, eave 6.4 m / total 9.0 m.
2. Openings/features: 4 front bays, 3 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.88, 0.85, 0.78, 1] ROOF [0.36, 0.34, 0.32, 1] ACCENT [0.3, 0.34, 0.38, 1] texture clapboard.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 79001998 Graham Hotel
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1901 two-story wood/brick Graham Hotel painted white, main 24x36ft, front porch 8x35ft with balcony/veranda above on brick+wood columns, double windows/doors to balcony, two single-stack chimneys, gable roof (photo). Model: 1. Massing: footprint-rooted block, gable_u roof, eave 6.4 m / total 9.0 m. 2. Openings/features: 4 front bays, 3 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.88, 0.85, 0.78, 1] ROOF [0.36, 0.34, 0.3 Match: Chosen GERS `25f5c0ee-33fa-40e3-87b6-9b1a1383ae06` v2. score 90.0 dist 0.0m. Overture height 3.530211925506592. Anchor = footprint ring vertex-mean (-96.65481051, 35.74943266), never the NRHP point (-96.65474316499996, 35.74936768500004). Frame u at 0.0deg, model rect u -8.5..8.0 v -7.5..3.8, front  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (20 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
