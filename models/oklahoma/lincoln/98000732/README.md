---
nrhp_ref: '98000732'
name: Prague City Hall and Jail
state: oklahoma
county: lincoln
city: Prague
address: 1116 Jim Thorpe Blvd.
gers_id: 5688e76e-b3a7-40ae-b080-d335f15d4a32
overture_version: 4
status: finished
held_reason: null
lon: -96.68540195
lat: 35.48813742
eave_height_m: 4.3
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000732.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000732.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000732
sculpt: sculpt.py
anchor:
  lon: -96.68540195
  lat: 35.48813742
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a15e95b0db2b58c08aecdee57dbe41400c6b7418dd2b58c037ee83e27dbe4140410b0918dd2b58c00de59f747dbe414057f9afbde02b58c0d228136d7dbe414004fb54bae02b58c0fd71b15879be4140063873fedc2b58c0ceed146179be414071789cfddc2b58c0b164d87278be4140ef40f8abdb2b58c06fa35c7578be4140a15e95b0db2b58c08aecdee57dbe4140
  bbox:
  - -96.6855921
  - 35.4880508
  - -96.6852827
  - 35.4882171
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

# 98000732 — Prague City Hall and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story brick Mission/Spanish Colonial Revival Prague City Hall+Jail, flat roof stone coping, west facade symmetrical Mission parapet pinnacle finial name plate, vestibule Mission parapet cartouche exposed rafters shingle roof, metal casement windows brick headers/sills (photo side).

## Match decision

Chosen GERS `5688e76e-b3a7-40ae-b080-d335f15d4a32` v4. score 90.0 dist 0.0m. Overture height 4.395824432373047.
Anchor = footprint ring vertex-mean (-96.68540195, 35.48813742), never the NRHP point
(-96.68528589799996, 35.488183836000076).
Frame u at 0.0deg, model rect u -17.24..10.81 v -9.58..8.81, front W.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 4.3 m / total 5.6 m.
2. Openings/features: 3 front bays, 7 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.6, 0.36, 0.28, 1] ROOF [0.42, 0.4, 0.38, 1] ACCENT [0.86, 0.8, 0.68, 1] texture brick.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 98000732 Prague City Hall and Jail
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: One-story brick Mission/Spanish Colonial Revival Prague City Hall+Jail, flat roof stone coping, west facade symmetrical Mission parapet pinnacle finial name plate, vestibule Mission parapet cartouche exposed rafters shingle roof, metal casement windows brick headers/sills (photo side). Model: 1. Massing: footprint-rooted block, flat roof, eave 4.3 m / total 5.6 m. 2. Openings/features: 3 front bays, 7 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.6, 0.36, 0.28, 1] ROOF [0.42, 0.4, 0.38, 1] Match: Chosen GERS `5688e76e-b3a7-40ae-b080-d335f15d4a32` v4. score 90.0 dist 0.0m. Overture height 4.395824432373047. Anchor = footprint ring vertex-mean (-96.68540195, 35.48813742), never the NRHP point (-96.68528589799996, 35.488183836000076). Frame u at 0.0deg, model rect u -17.24..10.81 v -9.58..8.81, Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (29 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
