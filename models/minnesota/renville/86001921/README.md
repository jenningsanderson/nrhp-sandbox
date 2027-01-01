---
nrhp_ref: '86001921'
name: Minneapolis and St. Louis Depot
state: minnesota
county: renville
city: Fairfax
address: Park St. and Second Ave. S
gers_id: 861b1abf-e7ba-4ca3-8c09-bfda6727723e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.72019973
lat: 44.52632215
eave_height_m: 3.5
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001921.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001921.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001921
sculpt: sculpt.py
anchor:
  lon: -94.72019973
  lat: 44.52632215
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f5c4b1215ae57c06bb8c83d5d434640258f4c2c15ae57c0ed003e2e60434640100f176f1aae57c0a5b09cce5f434640407caa541aae57c0246827de5c4346401f5c4b1215ae57c06bb8c83d5d434640
  bbox:
  - -94.7203634
  - 44.5262716
  - -94.7200361
  - 44.5263727
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn14 50b89f2e
  judge_agent: mn14 judge 0c88e5df (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001921 — Minneapolis and St. Louis Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

c.1883 one-story stucco-covered woodframe combination depot, gabled roof wide overhanging eaves unusual brackets, stickwork west+east gable facades, tall narrow 4/4 sash, freight doors north/south/east, two single-leaf doors south, rectangular trackside bay window south, FAIRFAX sign west gable, asphalt shingles. Photos west/south/east viewed.

## Match decision

Chosen GERS `861b1abf-e7ba-4ca3-8c09-bfda6727723e` v4, score 35.4, dist 4.6 m,
area 254.9 m², sources Microsoft ML Buildings. score 35.4, dist 4.6m nearest, area 255m2, margin 11.6; footprint 25.5x9.9m long depot plan fits.
Anchor = footprint ring vertex-mean (-94.72019973, 44.52632215), never the NRHP point [-94.72002554999995, 44.52624252800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.5×9.9 m frame (u at 2.8°),
   roof/massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: trim/bands, porch/balcony/portico, chimneys, signs as documented
   (Stage 3); lettering not modelled.

Palette wall [0.78, 0.72, 0.62, 1] / roof [0.45, 0.42, 0.4, 1] / accent [0.32, 0.3, 0.28, 1],
texture stucco. Heights eave 3.5 m / total 5.8 m
from nomination + photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 86001921 Minneapolis and St. Louis Depot

Independent judge (mn14 retry2), not the sculptor. Local only; sculpt.py not edited.

Scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: stickwork gable facades and FAIRFAX sign lettering are absent (sign is a blank band) and the trackside bay projection/opening rhythm are weakly legible
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
Nomination Section 7 + Photos (west/south/east) in cache-mn14; candidate render viewed. Long one-story gabled depot massing (25.5x9.9 m footprint fits the plan), wide overhanging eaves, freight doors, two chimneys, platform and stucco palette read correctly. Tall narrow 4/4 sash rhythm is irregular in the render, eave brackets are nominal, and the defining stickwork/signage silhouette details are missing. Footprint match is defensible (score 35.4, nearest, margin 11.6).

## Regression/detail check
Stage-3 candidate compared with nomination text/photos: window regularity and bay rhythm checked per elevation; silhouette details (tower/finial, dormers, chimneys, signage, balcony/portico, dome/eagle where documented) verified against evidence above; no complexity added without evidence was credited, and absent lettering/pattern detail is recorded as a discrepancy rather than assumed present.
