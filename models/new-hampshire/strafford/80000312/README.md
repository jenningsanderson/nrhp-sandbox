---
nrhp_ref: 80000312
name: New Durham Meetinghouse and Pound
state: new-hampshire
county: strafford
city: New Durham
address: Old Bay Rd.
gers_id: f6d7f968-6314-4bc2-9f79-8e44f39cccf1
overture_version: 2
status: finished
lon: -71.1273989
lat: 43.4242348
eave_height_m: 3.9
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000312.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000312.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000312
sculpt: sculpt.py
anchor:
  lon: -71.1273989
  lat: 43.4242348
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006ee3aa0d29c851c09d1782774db645400f26c5c727c851c051e2cee04ab645404c022f8e25c851c09dbb5d2f4db64540abbf14d426c851c0e9f010c64fb645406ee3aa0d29c851c09d1782774db64540
  bbox:
  - -71.1275057
  - 43.4241601
  - -71.1272922
  - 43.4243095
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 0b6cf77a-5eef-429e-bbf1-8d9450ebb49a
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000312 — New Durham Meetinghouse and Pound

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One story, 35x42 ft, 3 bays by 4, unpainted weathered clapboard, simple door/window treatment, windows boarded up, entrance east facade, pulpit west, large sliding barn door rear (west) wall c.1908, rubble/granite foundation, deteriorated; reduced from two stories 1838, external chimney/wood stove added then. Cattle pound 100 yd SW not modelled (structure). Photo viewed: weathered grey clapboard, boarded windows, barn door on gable end.

## Match decision

Top candidate f6d7f968 score 39.3 name 'Old Meetinghouse' dist 51.2 m area 144.1 m2, plan 13.5x10.8 m vs nomination 12.8x10.7 m: name+size convergence, confident despite NRHP point offset.
Anchor = footprint ring vertex-mean (-71.1273989, 43.4242348), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 35.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps/dormers as documented; lettering not modelled.

Heights eave 3.9 m / total 6.9 m from nomination form, stated dimensions and photo proportion.

## Judge reviews

# Judge review — 80000312 New Durham Meetinghouse and Pound
Judge agent: separate judge
Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Boarded windows are modelled as glazed sash; use boarded/weathered panels and note pound is omitted structure.
footprintProblem: none
One-storey 35x42-ft weathered clapboard block, east entrance and west sliding barn door match evidence.
3-by-4 bay rhythm is regular and simple, appropriate to meetinghouse.
External chimney and rubble foundation band are present.
Grey weathered palette is right, but glazing contradicts boarded-up condition in photo/text.
