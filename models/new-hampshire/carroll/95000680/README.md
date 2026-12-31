---
nrhp_ref: 95000680
name: Early Settlers Meeting House
state: new-hampshire
county: carroll
city: Leighton Corner
address: Jct. of Granite and Foggs Ridge Rds., Town of Ossipee
gers_id: 4431c4b7-39b7-4107-af0f-1b17e95ae696
overture_version: 2
status: finished
lon: -71.0284175
lat: 43.6788834
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000680.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000680.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000680
sculpt: sculpt.py
anchor:
  lon: -71.0284175
  lat: 43.6788834
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000956247e3d0c151c0152f6013e3d6454030e58dddcfc151c0aecd10d8e6d64540942efd4bd2c151c071dd3939e8d64540f9abb651d3c151c06dfe5f75e4d64540956247e3d0c151c0152f6013e3d64540
  bbox:
  - -71.0285229
  - 43.6788048
  - -71.0283121
  - 43.6789619
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8e4cb58c-b398-451e-819e-f6673c7b709e
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000680 — Early Settlers Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1.5-story gable meeting house NE gable front to Granite Rd, basement exposed SW/NW, clapboard cornerboards box cornice returns, corrugated-metal gable roof; wide platform across front, two 4-panel entries transoms peaked lintels, 12/8 gable window, sign; NW/SE sides three 12/8 windows each; rear two 12/8 + basement door. Photo 1 viewed.

## Match decision

Chosen 4431c4b7 score38.4 dist1.6m 175.2m2 12.8x13.7m; confident (nearest, size/form, junction address).
Chosen GERS `4431c4b7-39b7-4107-af0f-1b17e95ae696` v2, score 38.4, dist 1.6 m,
area 175.2 m², sources OpenStreetMap, Microsoft ML Buildings. Identity: confident.
Anchor = footprint ring vertex-mean (-71.0284175, 43.6788834), never the NRHP point
(-71.02832842899994, 43.67884949200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 158.7°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, signs as
   documented; lettering not modelled.

Heights eave 5.2 m / total 8.6 m. Eave 5.2m/ridge 8.6m 1.5-story tall meetinghouse; Overture height 6.5m mid-roof approx.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 95000680 Early Settlers Meeting House
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Add peaked lintels/transoms and sign lettering board detail at entries
footprintProblem: none
Gable meeting house, front platform, two entries, 12/8 gable/side windows and corrugated-metal roof match photo.
Entry trim simplified; basement exposure on SW/NW not shown.
Nearest size/form footprint at junction, confident.
