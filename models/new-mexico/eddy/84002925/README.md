---
nrhp_ref: '84002925'
name: Hodges-Runyan-Brainard House
state: new-mexico
county: eddy
city: Artesia
address: 504 W. Quay Ave.
gers_id: 80cfff1b-691c-455a-b633-c72665062a58
overture_version: 4
status: finished
held_reason: null
lon: -104.4028726
lat: 32.841372575
eave_height_m: 3.6
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002925.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002925.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002925
sculpt: sculpt.py
anchor:
  lon: -104.4028726
  lat: 32.841372575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000280a99d0c9195ac021f3b7f3b36b4040b1a888d3c9195ac0e78a5242b06b404005b0b783c7195ac0ffcc203eb06b40407c11c880c7195ac0a475afeeb36b4040280a99d0c9195ac021f3b7f3b36b4040
  bbox:
  - -104.4029435
  - 32.841316
  - -104.4028017
  - 32.8414292
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002925 — Hodges-Runyan-Brainard House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (looking northeast). Hodges-Runyan-Brainard small 1.5-story gable cottage artificial stone shotgun rectangular, porch across front, wooden shed room rear, shingled gabled roof wood gable ends windows pent roof gable base, wrought-iron porch supports replacements, rock-face blocks smooth lintels/sills painted white.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `80cfff1b-691c-455a-b633-c72665062a58` v4, score 90.0, dist 0.0 m,
area 162.3 m², sources Microsoft ML Buildings.
Score 90.0 point-in-footprint, 162m2 ML trace at 504 W. Quay even address north side front south (photo looking NE, road evidence). Anchor unverified.
Anchor = footprint ring vertex-mean (-104.4028726, 32.841372575), never the NRHP point
(-104.40288300399999, 32.84140085300004).

## Model / stages / palette / heights

1. Massing: narrow rectangular cottage front-gable roof, rear shed room.
2. Openings/features: front door/window under porch, gable window, side windows.
3. Refinement: porch iron supports/rail, pent band, steps.

Heights eave 3.6 m / total 6.9 m: 1.5 stories front-gable shotgun from Section 7/photo.
Gaps/inference: Rear shed simplified; iron supports as slender columns.

## Judge reviews

# Independent judge — 84002925 Hodges-Runyan-Brainard House (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`84002925-render.png`, 4 azimuths; stage-2 render `84002925-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 4/3.5/3/4/4 = 3.70
Verdict: PASS
Largest discrepancy: Front gable shows one window versus photo's three-window gable group
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Small 1.5-story gable-ended artificial-stone shotgun cottage, porch across front, white paint and point-in-footprint match photo/Section 7 well. Rear wooden shed room and wrought-iron porch supports are simplified.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: wood gable ends, pent roof at gable base and rock-face/smooth block contrast crude. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.
