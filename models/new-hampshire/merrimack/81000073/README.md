---
nrhp_ref: 81000073
name: Boscawen Public Library
state: new-hampshire
county: merrimack
city: Boscawen
address: King St.
gers_id: d8046a4f-77f4-4361-af87-e114437f52b4
overture_version: 2
status: finished
lon: -71.62504025
lat: 43.31931525
eave_height_m: 4.7
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000073
sculpt: sculpt.py
anchor:
  lon: -71.62504025
  lat: 43.31931525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005fee93a300e851c0b612ba4be2a84540a5660fb402e851c0b77a4e7adfa845402f6af7ab00e851c0950c0055dca84540d1afad9ffee751c06420cf2edfa845405fee93a300e851c0b612ba4be2a84540
  bbox:
  - -71.625165
  - 43.319224
  - -71.624916
  - 43.319406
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
  sculptor_agent: c2fc7c91-0eed-4a44-ac20-2f3e8b979c73
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000073 — Boscawen Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1912-13 one-storey brick Colonial Revival library by Guy Lowell, east side of King St facing west: semicircular pillared portico (two Doric + two half-engaged columns, half-circular granite steps), divided door with semicircular fanlight + half sidelights, mutuled cornices, two full-length 20/20 windows recessed under blind arches with marble keystone/imposts and iron grills, two end chimneys (south false), slate gable roof, ell with smaller rooms behind, bullseye window high on south chimney wall, dignified rear door. Photo 1 (west front) viewed.

## Match decision

confident: score 37.9, dist 2.1m, area 202m2, 14.9x14.4m; next candidates 27.9m+ rejected by distance/size. Rectangle outline incl rear ell; main reading room at front (+v, SW), ell behind. Chosen GERS `d8046a4f-77f4-4361-af87-e114437f52b4` v2, score 37.9,
dist 2.1 m, area 202 m². Anchor = footprint ring
vertex-mean (-71.62504025, 43.31931525), never the NRHP point [-71.62490313599994, 43.31932815600004].
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination.
2. Openings/features: bay rhythm, doors, windows, dormers/towers/bays per Section 7/photos.
3. Refinement: cornices/bands, porches, chimneys, steps, documented ornament.

Eave 4.7m/total 7.4m: one tall storey + slate gable from Photo 1; Overture height 4.13m corroborates eave scale. Unseen elevations follow the documented rhythm; inferences are
flagged in the match decision / height note above.

## Judge reviews

# Judge review — 81000073 Boscawen Public Library
Judge agent: 0b95d887-58a4-4c64-8755-92cbbff34b2d (separate judge)
Scores: M/O/F/Mat/FP = 4/4/3/4/4 = 3.80
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Portico has four freestanding columns and straight steps; rebuild as two Doric columns + two half-engaged columns on half-circular granite steps.
footprintProblem: none

Flank-gabled one-storey brick massing, rear ell, slate roof and end chimneys match Photo 1 and Section 7; footprint 14.9x14.4m is well filled by main block plus ell.
Front two full-length windows under blind-arch frames and central divided door read correctly, though arch tops are squared and fanlight/sidelights/grills are only implied.
Bullseye is placed high on an end wall and mutuled cornice is a plain band; chimney tops at 8.15m exceed the stated 7.4m total.
Side/rear windows follow the documented smaller-window rhythm without contradicting the text.
