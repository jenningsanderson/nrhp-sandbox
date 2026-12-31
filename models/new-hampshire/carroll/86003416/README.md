---
nrhp_ref: 86003416
name: Russell--Colbath House
state: new-hampshire
county: carroll
city: Albany
address: Kancamagus Hwy.
gers_id: 419b242c-881b-4a52-9590-d990de696408
overture_version: 2
status: finished
lon: -71.3398113
lat: 43.9957171
eave_height_m: 4.3
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003416.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003416.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003416
sculpt: sculpt.py
anchor:
  lon: -71.3398113
  lat: 43.9957171
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000063056454bed551c006137f1475ff4540a9d903adc0d551c0836275f574ff45403e82d19bc0d551c0607e5d3c72ff45402e4ec642bed551c0e32e675b72ff454063056454bed551c006137f1475ff4540
  bbox:
  - -71.339885
  - 43.9956737
  - -71.3397376
  - 43.9957605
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
  sculptor_agent: 8e4cb58c-b398-451e-819e-f6673c7b709e
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003416 — Russell--Colbath House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Early-1830s 1.5-story center-chimney cape, unpainted cedar clapboard, wood-shingle gable roof, close eaves; long south front center 6-panel door sidelights/pilasters/pseudo-pedimental entablature, two 9/6 windows each side; gable ends 9/6 first + 6/6 second + attic louver; rear center 1-story bathroom projection shed roof; center chimney south of ridge, concrete cap. Historic photo viewed.

## Match decision

Chosen 419b242c name-sim1.00 'Russell-Colbath House' score25 dist69.1m (NR point offset N), 106m2 11.5x9.2m cape; confident by exact name+form. Rejected 668c7ae3 'Russell-Colbath Barn' 321m2.
Chosen GERS `419b242c-881b-4a52-9590-d990de696408` v2, score 25.0, dist 69.1 m,
area 106.0 m², sources OpenStreetMap, Microsoft ML Buildings. Identity: confident.
Anchor = footprint ring vertex-mean (-71.3398113, 43.9957171), never the NRHP point
(-71.33981256299995, 43.99638379800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 2.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, signs as
   documented; lettering not modelled.

Heights eave 4.3 m / total 7.1 m. Eave 4.3m/ridge 7.1m 1.5-story cape proportion; Overture height 4.6m approx eave.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (stage-5, judge HELD 3.20): gable ends corrected to the documented one 9/6 first-floor + one smaller 6/6 second-floor + attic louver per end, removing the invented regular 4+2 window rows (regression/detail failure). Chimney accent muted from too-red to weathered brick with a concrete cap. Regression/detail: 5-bay south front with sidelight door unchanged and regular.

## Judge reviews

# Judge review — 86003416 Russell--Colbath House
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 4/2/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Fix gable ends to one 9/6 + one 6/6 + attic louver (now 4 lower windows each end)
footprintProblem: none
Center-chimney cape, 5-bay south front with sidelight door and rear shed projection match evidence.
Gable-end openings are invented regular rows, contradicting documented single windows — regression/detail failure.
Unpainted cedar/wood-shingle palette plausible; chimney accent too red. Exact-name identity confident.

## Re-judge after stage 5
Re-judge scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Window trim reads reddish against unpainted cedar palette
footprintProblem: none
Gable ends corrected to documented one 9/6 + one 6/6 + attic louver per end, removing invented regular rows; chimney muted with concrete cap.
Center-chimney cape massing and regular 5-bay south front unchanged. Improvement +0.40 over prior 3.20.
