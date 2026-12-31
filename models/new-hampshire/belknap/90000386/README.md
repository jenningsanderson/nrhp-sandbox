---
nrhp_ref: 90000386
name: First Congregational Church
state: new-hampshire
county: belknap
city: Alton
address: Church St, W of Main St.
gers_id: aa93f671-75c7-4e40-a5cb-93781369a4ee
overture_version: 4
status: finished
held_reason: null
lon: -71.22177206250001
lat: 43.45471435
eave_height_m: 5.5
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000386
sculpt: sculpt.py
anchor:
  lon: -71.22177206250001
  lat: 43.45471435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006670ef752dce51c0d55e44db31ba4540fa85b24b2fce51c0e4897b8736ba454094162eab30ce51c026db656435ba45403af6a22c32ce51c0cbb1063939ba4540c1a2c79434ce51c04fb0ff3a37ba4540c235d2ad32ce51c0049b296332ba4540fec0b05733ce51c0eca012d731ba45408d98d9e731ce51c083b4102e2eba45406670ef752dce51c0d55e44db31ba4540
  bbox:
  - -71.2219593
  - 43.4545343
  - -71.2215247
  - 43.4548713
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c2da68ff-235b-4664-9f42-52e2b6b5d0d5
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000386 — First Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF)

1853-54 Greek Revival church, NW gable front to Church St: main block u[-7.8,5.9] v[-2.1,16.8] in footprint frame, pedimented box cornice, paneled corner pilasters, tall 12/12 windows 2 front side bays + 3 each lateral, round stained-glass + 6/6 attic window rear gable; 3-stage tower projecting at front centre, double doors with peaked head, panel above, windowless 2nd stage, open belfry with railing, tall pyramidal flush-boarded spire with weathervane globe; 1.5-storey gabled vestry NE side extending SE (2/2 windows, 4 NE/2 SW, centre entry with hood, brick chimney); 1-storey shed rear addition. Text read; photo sheet render incomplete, form from Section 7.

## Match decision

confident: top score 90 point-in-footprint 643.6m2, L-outline exactly main block + vestry (+SW strip); complex modelled as documented components. Chosen GERS `aa93f671-75c7-4e40-a5cb-93781369a4ee` v4, score 90.0,
dist 0.0 m, area 643.6 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.22177206250001, 43.45471435), never the NRHP point
(-71.22178588199995, 43.45483596100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower per nomination (u at 30°).
2. Openings/features: doors, sash/louver rhythm per Section 7/photos.
3. Refinement: cornices/bands, chimneys, porch/steps, shutters/dormers as documented.

White clapboard, dark roof, dark glazing/shutters. Heights eave 5.5 m /
total 19.0 m from nomination form and photo proportion. Unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 90000386 First Congregational Church
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Detail peaked-head double doors, belfry railing and vestry hood/chimney placement.
footprintProblem: none
Main gable block, NE vestry, rear shed and projecting three-stage tower/spire match L footprint.
Front/lateral tall windows, rear round/attic windows and vestry 2/2 rhythm are regular.
Spire with globe finial, corner pilasters and bands capture silhouette; photo evidence was incomplete so form rests on Section 7.
Confident point-in-footprint complex; footprint 4.
