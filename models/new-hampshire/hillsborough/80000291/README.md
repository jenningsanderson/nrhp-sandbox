---
nrhp_ref: 80000291
name: Stark, Gen. George, House
state: new-hampshire
county: hillsborough
city: Nashua
address: 22 Concord St.
gers_id: 05b02b95-4ab0-47da-bb26-60ab8167cd75
overture_version: 2
status: finished
held_reason: null
lon: -71.4673102625
lat: 42.76804244375
eave_height_m: 7.5
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000291.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000291.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000291
sculpt: sculpt.py
anchor:
  lon: -71.4673102625
  lat: 42.76804244375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000005e807d74eadd51c0cb47f71851624540b8f6f4c7eadd51c0f0b380bf4e62454064856c6aeadd51c02b42fba24e6245402ffce07ceadd51c0ba449a1d4e624540ad3a06bfe8dd51c0494739984d62454036f0fed3e8dd51c0cd11e8024d6245403d2cd49ae6dd51c05ce674594c62454054579984e6dd51c091555bfb4c62454067dc2ffae5dd51c07fea69d14c62454019598d80e5dd51c0a1b4dc3e50624540bf0754a4e7dd51c000a370e2506245403c9c65bbe7dd51c078352f3d50624540d1fc7b3ae8dd51c0a1e2ee62506245406072480fe8dd51c05387269a516245402f5e3d38e9dd51c0f4da11f35162454041c92e62e9dd51c0d1f0c1c6506245405e807d74eadd51c0cb47f71851624540
  bbox:
  - -71.4674549
  - 42.767955
  - -71.4671327
  - 42.7681259
publishable: true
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000291 — Stark, Gen. George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Asymmetrical two-story Italian villa, fieldstone/granite foundation, four brick chimneys flaring caps, south facade dominated by three-story tower low hip bracketed cornice, arched entrance Corinthian portico, arched window above, flush-board third story paired arched windows all sides belvedere; east main block N-S low gable flush board, central arched window, balcony consoles/balustrade, tall arched door-window, east arcaded veranda; west two-section wing low hip/gable, semicircular arched 2nd windows, one-story arcaded veranda full south length glazed east bays. Photos south/west + south facade.

## Match decision

confident: score56.3 dist0.4 area305 point-at-footprint, triangular-lot villa form. Chosen GERS `05b02b95-4ab0-47da-bb26-60ab8167cd75` v2, score 56.3,
dist 0.4 m, area 305.4 m². Anchor = footprint ring vertex-mean
(-71.4673102625, 42.76804244375), never the NRHP point [-71.46728490099997, 42.768079605000025].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at -19.6°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/columns/balustrade, tower/
   dormer/steps as documented; lettering not modelled.

Heights eave 7.5 m / total 12.8 m from nomination form and
photo proportion. Unseen elevations follow documented rhythm; gaps flagged in
match decision. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000291 Stark, Gen. George, House
Judge agent: ed95268d-a095-4f70-9066-055bf6d286cd
Final scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Add the east arcaded veranda and flaring chimney caps/shutters; make the west veranda arches glazed openings rather than windows on a wall line.
footprintProblem: none

Asymmetrical Italian villa massing—three-story south tower with paired belvedere arches, east gabled block with balcony, west wing with full veranda—matches both south photos and the confident footprint.
Arched openings, portico columns, brackets, balcony rail and four brick chimneys are present, though chimney caps do not flare and west shutters are absent.
East veranda is missing and the west arcade reads as columns plus applied arch windows, but silhouette and bay rhythm are convincing.
