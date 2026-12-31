---
nrhp_ref: '06000116'
name: Olustee Public Library and Park
state: oklahoma
county: jackson
city: Olustee
address: S side 4th St. bet. C & D Sts.
gers_id: 8b5147e6-134d-4dbf-813c-2cb8ea97aed7
overture_version: 4
status: finished
held_reason: null
lon: -99.42324884
lat: 34.5482065
eave_height_m: 3.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000116.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000116.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000116
sculpt: sculpt.py
anchor:
  lon: -99.42324884
  lat: 34.5482065
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c59a801516db58c02bb7fea72c4641403034322317db58c042f9cca32c4641403034322317db58c056fa64202a46414078b81d1a16db58c00801f9122a464140c59a801516db58c02bb7fea72c464140
  bbox:
  - -99.4232872
  - 34.548159
  - -99.4232229
  - 34.5482378
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 06000116 — Olustee Public Library and Park

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

1936 WPA native-stone library 18x35ft in park centre, random ashlar beaded mortar, front-gabled asphalt roof, parapeted gables with concrete coping, stone buttresses, entry porch with slanted supports+stone wing walls, LIBRARY panel above door, metal 6/3 side and 4/2 front/rear hopper windows, concrete lug sills/keystones. Photos viewed (distant front).

## Match decision

Chosen GERS `8b5147e6-134d-4dbf-813c-2cb8ea97aed7` v4, score 35.6, dist 4.4 m,
area 50.2 m², Overture height None, sources ['OpenStreetMap'].
score 35.6 dist 4.4m area 50.2 margin 35.6; 5.9x8.7m close to 18x35ft (5.5x10.7) allowing porch; identity confident. Anchor = footprint ring vertex-mean (-99.42324884, 34.54820650), never the NRHP point [-99.42324131699996, 34.54811919800005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 5.9×8.7 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

Heights eave 3.4 m / total 5.0 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 06000116 Olustee Public Library and Park
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: footprint shorter than 18x35ft and LIBRARY panel/lettering absent; hopper window pattern simplified.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Native-stone front-gable, parapeted gables, buttresses, entry porch/wing walls fit distant photo. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: buttresses/porch silhouette correct; no spurious chimney/dormers; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.
