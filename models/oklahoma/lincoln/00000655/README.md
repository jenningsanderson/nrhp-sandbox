---
nrhp_ref: '00000655'
name: St. Stephen's Episcopal Church
state: oklahoma
county: lincoln
city: Chandler
address: 812 Blaine Ave.
gers_id: 400d8bd6-852b-414d-ad7a-a4c44a157db9
overture_version: 2
status: finished
held_reason: null
lon: -96.8829354
lat: 35.70233441
eave_height_m: 4.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000655.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000655.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000655
sculpt: sculpt.py
anchor:
  lon: -96.8829354
  lat: 35.70233441
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000005b7ff12823858c0667d6f78e6d941407050b120833858c08af72d84e6d94140164d6727833858c0799274cde4d94140acb3b519823858c0ead78cc2e4d941406af2391c823858c0f629221ee4d94140b21a01cb803858c01471df0fe4d9414089844ab7803858c0537cd7fbe8d94140405c8308823858c035351a0ae9d9414005b7ff12823858c0667d6f78e6d94140
  bbox:
  - -96.883005
  - 35.7022724
  - -96.8828562
  - 35.7024243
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

# 00000655 — St. Stephen's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1899 Late Gothic Revival sandstone church 29x50ft, steep 12:16 E-W gable, battered buttresses N/S, pointed-arch stained glass, small intersecting gable over entry at west end of north side, shingled gable (photo).

## Match decision

Chosen GERS `400d8bd6-852b-414d-ad7a-a4c44a157db9` v2. score 90.0 dist 0.0m. Overture height 4.253424644470215.
Anchor = footprint ring vertex-mean (-96.88293540, 35.70233441), never the NRHP point
(-96.88289548899996, 35.70239484000007).
Frame u at 0.0deg, model rect u -7.6..7.6 v -4.4..4.4, front W.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, gable_u roof, eave 4.2 m / total 8.6 m.
2. Openings/features: 1 front bays, 4 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.62, 0.52, 0.4, 1] ROOF [0.35, 0.3, 0.26, 1] ACCENT [0.25, 0.3, 0.38, 1] texture stone.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 00000655 St. Stephen's Episcopal Church
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1899 Late Gothic Revival sandstone church 29x50ft, steep 12:16 E-W gable, battered buttresses N/S, pointed-arch stained glass, small intersecting gable over entry at west end of north side, shingled gable (photo). Model: 1. Massing: footprint-rooted block, gable_u roof, eave 4.2 m / total 8.6 m. 2. Openings/features: 1 front bays, 4 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.62, 0.52, 0.4, 1] ROOF [0.35, 0.3, 0.26, Match: Chosen GERS `400d8bd6-852b-414d-ad7a-a4c44a157db9` v2. score 90.0 dist 0.0m. Overture height 4.253424644470215. Anchor = footprint ring vertex-mean (-96.88293540, 35.70233441), never the NRHP point (-96.88289548899996, 35.70239484000007). Frame u at 0.0deg, model rect u -7.6..7.6 v -4.4..4.4, front  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (19 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
