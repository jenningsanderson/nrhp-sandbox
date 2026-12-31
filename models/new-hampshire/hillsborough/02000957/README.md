---
nrhp_ref: 02000957
name: Brick Schoolhouse
state: new-hampshire
county: hillsborough
city: Sharon
address: 432 NH 123
gers_id: 2a53ea9d-dc70-4dba-88dc-cd8c7224bc43
overture_version: 2
status: finished
lon: -71.9162544
lat: 42.815054225
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000957.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000957.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000957
sculpt: sculpt.py
anchor:
  lon: -71.9162544
  lat: 42.815054225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000088ef69f3a4fa51c075c7629b54684540ff983160a4fa51c0238dc00e52684540ee7893dfa2fa51c035b0fac85268454077cfcb72a3fa51c01caa73565568454088ef69f3a4fa51c075c7629b54684540
  bbox:
  - -71.9163178
  - 42.8150042
  - -71.916191
  - 42.8151043
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 5.0
  - 4.0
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

# 02000957 — Brick Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

1832 one-story Greek Revival brick schoolhouse, 26x30 ft, lengthwise to Route 123, front-gable facade facing south, granite foundation, wood-shingle gable roof, interior brick end chimney at rear north below ridge on west slope, centered south entry with fixed 10-pane window each side, two 12/12 sash on each of east/west/north elevations, flagpole above entry. Photo 1 viewed (east side + south gable). Evidence quality: text+photos. Mapillary not used — NPS
text/photos sufficient. Heights eave 3.6 m / total 6.2 m
estimated from story count and photo proportion (no Overture height relied on).

## Match decision

Chosen GERS `2a53ea9d-dc70-4dba-88dc-cd8c7224bc43` v2, score 3.5, dist 36.5 m,
area 70.5 m², sources OpenStreetMap, Microsoft ML Buildings. assumptive identity_held: top candidate 36.5m north, score 3.5, but footprint is exactly 7.9x9.1m = nomination 26x30 ft, oriented lengthwise NNW with gable end south toward road, and next candidate is 190m away; size/orientation/isolation convergence justifies sculpting despite >25m locator offset.
Anchor = footprint ring vertex-mean (-71.9162544, 42.8150542), never the NRHP point
(-71.91611734499998, 42.814696628000036).

## Model / stages

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 18.1°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photo.
3. Refinement: bands/cornices, chimneys, porch/steps/bays as documented;
   lettering not modelled. Unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 02000957 Brick Schoolhouse
Judge agent: separate judge
Final scores: 4/5/4/4/4 = 4.20
Verdict: PASS
Largest discrepancy: Foundation band is pale accent rather than gray granite; darken it and sharpen Greek Revival trim.
footprintProblem: none
One-story front-gable brick block at exact 26x30 ft footprint scale, steep wood-shingle roof and rear interior chimney below ridge match photo/Section 7.
Centered south entry flanked by fixed windows and exactly two tall sash on each other elevation; regularity correct, no invented bays.
Flagpole above entry, steps and small sign/plaque box present; trim band reads as eave entablature.
Assumptive match scrutinized: locator 36.5 m off, but exact dimensions, lengthwise orientation to road and 190 m isolation make identity convincing; footprintProblem none.
