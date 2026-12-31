---
nrhp_ref: '79000784'
name: Caldwell Carnegie Library
state: idaho
county: canyon
city: Caldwell
address: 1101 Cleveland Blvd.
gers_id: fe3552af-bc58-4fc6-a271-726384889251
overture_version: 2
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.686064008
lat: 43.662181575
eave_height_m: 5.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000784.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000784.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000784
sculpt: sculpt.py
anchor:
  lon: -116.686064008
  lat: 43.662181575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000bcad9e0e92b5dc0e98e0fc4c3d44540edc49bebea2b5dc06cddbc27c5d44540935ff536ec2b5dc08aa07b20c3d445404d77e805e92b5dc0270120ddbed44540e322522ee82b5dc074982f2fc0d445402a8d98d9e72b5dc0f790f0bdbfd445400dd3ad8de72b5dc0f1153834c0d445401fb4684be72b5dc050c24cdbbfd44540670dde57e52b5dc055bbcbeac2d44540909d5cf8e62b5dc0cbe5f516c5d44540d14433aae72b5dc031b19effc3d445407db669c7e82b5dc02473767cc5d445400bcad9e0e92b5dc0e98e0fc4c3d44540
  bbox:
  - -116.6862924
  - 43.6620747
  - -116.685873
  - 43.6622768
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 79000784 — Caldwell Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

one-story brick Renaissance Revival, raised foundation, three windows each side of centered Doric portico, parapeted pediments over porch and central bay, compound round arch, sandstone plaque/disc 1913, double-hung sash with mullions, low brick parapet with metal cornice, rectangular shape with rear T addition, 1929 portico, 1950 rear basement addition barely visible. Photo view of front from south.

## Match decision

point-in-footprint score90 dist0 area408m2, 25.4x22.3m T-ish outline fits rectangular block + rear T; rejected Caldwell Public Library 155m away (modern library).
Anchor = footprint ring vertex-mean (-116.686064008, 43.662181575), never the NRHP point
(-116.68619857799996, 43.66219470200008). Overture 2026-12-16.0, GERS fe3552af-bc58-4fc6-a271-726384889251 v2,
score 90.0, dist 0.0m, area 407.5m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u -43deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 5.4 m / total 6.8 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.52, 0.3, 0.22, 1], roof [0.3, 0.28, 0.26, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: exact rear T extent and side bay counts conservative; lettering/disc inscription not modelled. Mapillary not used — nomination text/photos were sufficient.

## Judge reviews

Scores: 4.0/4.0/3.5/3.5/4.0 = 3.80
Verdict: PASS
Largest discrepancy: Solid portico volume with columns applied to its face, not the open Doric portico with compound arch and plaque
footprintProblem: none
