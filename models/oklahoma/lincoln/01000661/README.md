---
nrhp_ref: '01000661'
name: Rock Cafe
state: oklahoma
county: lincoln
city: Stroud
address: 114 W. Main St.
gers_id: 8b529fe5-050a-439b-9e03-c239b3cebc29
overture_version: 2
status: finished
held_reason: null
lon: -96.65450535
lat: 35.74874248
eave_height_m: 4.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000661.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000661.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000661
sculpt: sculpt.py
anchor:
  lon: -96.65450535
  lat: 35.74874248
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000046be6dae12958c09efbbcf3d5df414033ef82d2e12958c0e4535b45dadf4140087b6efce42958c0f08b4b55dadf41402cf52c08e52958c0c9247e20d4df4140cdc41968e32958c08e68f118d4df4140af665364e32958c0dab749fbd5df4140046be6dae12958c09efbbcf3d5df4140
  bbox:
  - -96.654604
  - 35.7486602
  - -96.6544081
  - 35.7488505
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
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

# 01000661 — Rock Cafe

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936-39 tall one-story coursed rubble sandstone cafe, flat roof parapet, tin pent roof wrapping walls, five-bay north facade central entry, large shouldered stone chimney between western windows, corner pilasters with pyramidal concrete caps, painted sign band (photos).

## Match decision

Chosen GERS `8b529fe5-050a-439b-9e03-c239b3cebc29` v2. score 90.0 dist 0.0m. Overture height 3.5462822914123535.
Anchor = footprint ring vertex-mean (-96.65450535, 35.74874248), never the NRHP point
(-96.65443013499998, 35.748730598000066).
Frame u at 0.0deg, model rect u -8.8..8.8 v -3.0..11.8, front N.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 4.4 m / total 5.0 m.
2. Openings/features: 5 front bays, 3 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.55, 0.42, 0.32, 1] ROOF [0.42, 0.4, 0.38, 1] ACCENT [0.22, 0.26, 0.3, 1] texture stone.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 01000661 Rock Cafe
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1936-39 tall one-story coursed rubble sandstone cafe, flat roof parapet, tin pent roof wrapping walls, five-bay north facade central entry, large shouldered stone chimney between western windows, corner pilasters with pyramidal concrete caps, painted sign band (photos). Model: 1. Massing: footprint-rooted block, flat roof, eave 4.4 m / total 5.0 m. 2. Openings/features: 5 front bays, 3 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.55, 0.42, 0.32, 1] ROOF [0.42, 0.4, 0.38, 1 Match: Chosen GERS `8b529fe5-050a-439b-9e03-c239b3cebc29` v2. score 90.0 dist 0.0m. Overture height 3.5462822914123535. Anchor = footprint ring vertex-mean (-96.65450535, 35.74874248), never the NRHP point (-96.65443013499998, 35.748730598000066). Frame u at 0.0deg, model rect u -8.8..8.8 v -3.0..11.8, fro Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (11 effective win calls, 10 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
