---
nrhp_ref: 83001144
name: Crockett, John, House
state: new-hampshire
county: rockingham
city: Stratham
address: 245 Portsmouth Ave.
gers_id: dd2b929d-451e-4222-8542-8d921d685c2e
overture_version: 4
status: finished
lon: -70.899295043
lat: 43.040743986
eave_height_m: 6.2
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001144
sculpt: sculpt.py
anchor:
  lon: -70.899295043
  lat: 43.040743986
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000075fcbc4e8fb951c038bc2022358545403b4ca02d8cb951c0fcb1a43737854540b220de848cb951c096e6fb4e38854540f3f5c65a8db951c02bee89bf378545406aca04b28db951c0c522e1d6388545409945cdfc8fb951c0d865f84f3785454075fcbc4e8fb951c038bc202235854540
  bbox:
  - -70.8994133
  - 43.040684
  - -70.8991808
  - 43.0407971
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
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001144 — Crockett, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1760 simplified Georgian 5x2-bay 2.5-story frame house ~31ft wide, gable asphalt roof, central brick chimney corbelled cap, feather-edge clapboard (dark in photo), granite foundation, center south entrance 5-light transom pilasters/architrave, 9/6 first-story 6/6 second-story sash, 1-story 2x1-bay east wing gable roof. Photo 1 viewed.

## Match decision

Chosen dd2b929d score39.4 dist0.6m 118.2m2, L-plan main+wing matching text; next 15.6m. Confident (nearest, plan convergence). Chosen GERS `dd2b929d-451e-4222-8542-8d921d685c2e` v4, score 39.4,
dist 0.6 m, area 118.2 m².
Anchor = footprint ring vertex-mean (-70.899295043, 43.040743986), never the NRHP point
(-70.89919402299995, 43.04078140900003).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 24.3°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, shutters/sign band as documented; lettering not modelled.

Heights eave 6.2 m / total 8.9 m from nomination form, story count and
photo proportion. Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 83001144 Crockett, John, House
Judge agent: b9dd215c-4307-4040-a905-e8d665c42193
Scores: M/O/F/Mat/FP = 4/4/3/3/5 = 3.80
Final scores: 4/4/3/3/5 = 3.80
Verdict: PASS
Largest discrepancy: Chimneys/foundation band are near-white accent; make chimney brick and foundation granite, add door pilasters/transom.
footprintProblem: none

Footprint L-plan matched exactly: 2.5-story gable main block plus 1-story east gable wing, central ridge chimney.
South facade reads 5 bays with center door and regular sash rhythm; side elevations 2 bays, wing 2 front windows, per Section 7/photo.
Dark clapboard and asphalt gable suit the dark house in the photo; eave/total heights plausible for 2.5 stories.
Regression check: no invented dormers/shutters; main loss is entrance detail (5-light transom, wide pilasters, architrave) reduced to a lintel box.
Identity confident: nearest footprint, L-plan convergence with text.
