---
nrhp_ref: '99001277'
name: Sandpoint High School
state: idaho
county: bonner
city: Sandpoint
address: 102 S. Euclid Ave.
gers_id: 38faea7b-3343-4744-bdf8-ddb2444a435d
overture_version: 2
status: finished
held_reason: null
lon: -116.5546961
lat: 48.2726251625
eave_height_m: 11.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001277.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001277.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001277
sculpt: sculpt.py
anchor:
  lon: -116.5546961
  lat: 48.2726251625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000dc99aecc80235dc0a604696be92248408dae772483235dc0ca501553e9224840346612f582235dc01c0c7558e122484094ea4ceb80235dc03981446ee12248401d7233dc80235dc023032fe9de224840b58b69a67b235dc082678c20df224840d24554f27b235dc0758e01d9eb22484029931ada80235dc06a28ffa4eb224840dc99aecc80235dc0a604696be9224840
  bbox:
  - -116.5548793
  - 48.2724277
  - -116.554422
  - 48.2728225
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001277 — Sandpoint High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Three-story red brick Classical Revival high school 140x95ft, flat roof, terra cotta battlement parapet, cream terra cotta horizontal bands, entrance east with arched terra cotta surround and stair tower, rectangular and arched wood windows, gymnasium/auditorium stacked tallest on west. Photos: SE, NE, east stair tower and entry detail.

## Match decision

Point-in-footprint score 90, area 1250m2 vs documented 42.7x29.0m=1238m2 exact scale convergence.
Confidence: high. Candidate score 90.0, dist 0.0m,
area 1250.0m2, Overture height 10.565731048583984.
Anchor = footprint ring vertex-mean (-116.5546961, 48.2726251625), never the NRHP point
(-116.55455361599996, 48.27246308600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 92°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 11.4 m / total 12.2 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.28, 0.2, 1], roof [0.3, 0.26, 0.24, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Stage-5 fix (2026-12-30)

Openings rebuilt to full documented rhythm: eight bays either side of tower on east facade (arched top floor, terra-cotta piers), six-bay side and rear elevations (no longer blank), plain dark sash with wall baseColorFactor; arched entry enlarged, stair tower outset with stacked arched windows, battlement parapet carried around front/sides/tower, cream bands retained; chimney capped at documented total 12.2 m. Openings offset from model centre.
`rounds/stage-5.gltf` = `candidate.gltf` (sculpt.py no-args). Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Judge reviews

# Independent judge — stage-3 — 99001277 Sandpoint High School

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3.5
- openings/bays: 2.5
- features: 3
- materials/color: 4
- footprint fit: 4.5
- mean: 3.5

## Verdict
FAIL

## Largest discrepancy
East facade fenestration covers only part of the documented bay rhythm, side elevations are largely blank, and arched entry/stair tower/battlement parapet barely read.

## footprintProblem
false — Point-in-footprint and 140x95 ft scale convergence (1,250 vs 1,238 m2); identity verified.

## Final — independent re-judge stage-5 (2026-12-30)

Method: independent re-judge (not sculptor); rendered rounds/stage-5.gltf in 4 rotations (azimuth 0/90/180/270), regression-checked against stage-3 renders, compared with cache-tranche2-2 nomination text/photos. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped, Miller/Rialto identity caps applied.

## Final scores
- massing/roof: 3.5
- openings/bays: 4
- features: 3.5
- materials/color: 4
- footprint fit: 4.5
- mean: 3.9

## Verdict
PASS

## Largest discrepancy
Full east/side/rear bay rhythm, battlement parapet, cream bands and brick now read vs stage-3 with no regression; stair tower/arched entry remain small relative to the photo.

## footprintProblem
false — Point-in-footprint and 140x95 ft scale convergence (1,250 vs 1,238 m2); identity verified.
