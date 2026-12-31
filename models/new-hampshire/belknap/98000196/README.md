---
nrhp_ref: 98000196
name: Smith Meeting House
state: new-hampshire
county: belknap
city: Gilmanton
address: Jct. of Smith Meetinghouse, Parsonage Hill, and Joe Jones Rds.
gers_id: 407a0915-47c7-44ca-afbf-f30154dcc87e
overture_version: 4
status: finished
held_reason: null
lon: -71.36303347500001
lat: 43.41609865
eave_height_m: 4.3
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000196
sculpt: sculpt.py
anchor:
  lon: -71.36303347500001
  lat: 43.41609865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001891cdfa39d751c01fd37f7b43b5454094c0e61c3cd751c02abd80a845b54540045cebe63dd751c0c6d56df541b54540becc66c43bd751c0bceb6cc83fb545401891cdfa39d751c01fd37f7b43b54540
  bbox:
  - -71.3631532
  - 43.416009
  - -71.3629138
  - 43.4161883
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

# 98000196 — Smith Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF)

One-storey meeting house 48.5x38.5ft (14.8x11.7m; footprint 12.9x15.3m), SW facade two 5-panel doors, 3 gallery windows above (centre stained glass), wooden steps; 4 evenly spaced 6/6 windows each side, heavy eaves cornice returns; rear NE 2 first-floor windows + 6/6 gable window, two exterior brick chimneys stepped above roof at rear wall; clapboard, wood-shingle roof, split granite foundation. Photo 1 viewed: white, side 4 windows, front doors/gallery windows, rear chimney visible.

## Match decision

confident: top score 36.7 dist 3.3m margin over 19.1, 195.3m2 rectangle matching stated dimensions. Chosen GERS `407a0915-47c7-44ca-afbf-f30154dcc87e` v4, score 36.7,
dist 3.3 m, area 195.3 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.36303347500001, 43.41609865), never the NRHP point
(-71.36290545699995, 43.416078123000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower per nomination (u at -35°).
2. Openings/features: doors, sash/louver rhythm per Section 7/photos.
3. Refinement: cornices/bands, chimneys, porch/steps, shutters/dormers as documented.

White clapboard, dark roof, dark glazing/shutters. Heights eave 4.3 m /
total 7.4 m from nomination form and photo proportion. Unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 98000196 Smith Meeting House
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Distinguish center stained-glass gallery window and stepped exterior rear chimneys.
footprintProblem: none
One-story meeting house dimensions and gable form match stated 48.5x38.5 ft and footprint.
Two front doors, three gallery windows, four side windows and rear pair/gable window follow photo/text.
Heavy cornice band, steps and rear chimney boxes present; wood-shingle roof color plausible.
Confident rectangle matching dimensions; footprint 4.
