---
nrhp_ref: 89002059
name: First Baptist Church of Gilmanton
state: new-hampshire
county: belknap
city: Gilmanton
address: Province Rd./NH 107, .25 mi. N of Stage Rd.
gers_id: 2f17c0ea-6554-434a-9504-7f1c02eb1107
overture_version: 4
status: finished
held_reason: null
lon: -71.35351281666667
lat: 43.381011916666665
eave_height_m: 5.2
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002059
sculpt: sculpt.py
anchor:
  lon: -71.35351281666667
  lat: 43.381011916666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ccd9965ca0d651c0372c5789c3b04540dee8633ea0d651c00d09cecfc3b0454037aa2e3b9fd651c0437eece4c2b04540ebe40cc59dd651c0530b804cc6b0454084e51945a0d651c0102a2790c8b04540f53b03d9a1d651c0bf7ff3e2c4b04540ccd9965ca0d651c0372c5789c3b04540
  bbox:
  - -71.3536284
  - 43.3809477
  - -71.3533795
  - 43.3811207
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: c2da68ff-235b-4664-9f42-52e2b6b5d0d5
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002059 — First Baptist Church of Gilmanton

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF)

1842 Greek Revival wooden church, SW gable front to Province Rd, rectangular post-and-beam main block, flush-boarded pediment, 4 pilasters/3 bays: central tall 20/20 sash, side doors with short 7/7 windows above, board landing; 3 tall 20/20 windows each lateral facade; rear gable 6/6 attic window; brick chimneys each roof slope near NE end; two-stage square belfry astride SW ridge, flush boarding, corner+flanking pilasters, rectangular louvers, pedimented cornice each side, low-pitched gable cap. Photo 1 viewed. Horsesheds are second contributing building, not in chosen footprint, not modelled.

## Match decision

confident: top score 90 point-in-footprint, area 205.2m2; ML outline squarish 14.5x14.7m so main block modelled 12x14.7m inside it. Chosen GERS `2f17c0ea-6554-434a-9504-7f1c02eb1107` v4, score 90.0,
dist 0.0 m, area 205.2 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.35351281666667, 43.381011916666665), never the NRHP point
(-71.35351989599997, 43.38106612900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower per nomination (u at -32°).
2. Openings/features: doors, sash/louver rhythm per Section 7/photos.
3. Refinement: cornices/bands, chimneys, porch/steps, shutters/dormers as documented.

White clapboard, dark roof, dark glazing/shutters. Heights eave 5.2 m /
total 13.5 m from nomination form and photo proportion. Unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 89002059 First Baptist Church of Gilmanton
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Rematch squarish 14.5x14.7 m ML outline; model main block is inset 12 m wide within it.
footprintProblem: too-big
Greek Revival gable church with two-stage belfry and low gable cap matches photo.
Central tall window, side doors with short windows above, three lateral windows and rear attic window are exact.
Pilasters, landing, pedimented belfry cornices and paired chimneys present.
Point-in-footprint identity confident but outline too big/squarish; horsesheds omitted as separate building.
