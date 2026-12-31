---
nrhp_ref: '82001628'
name: Caruthers House
state: arizona
county: yuma
city: Yuma
address: 441 2nd Ave.
gers_id: 7e065de3-4f5b-4eef-b5b2-3ab270adb336
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62190389
lat: 32.71915444
eave_height_m: 3.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001628.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001628.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001628
sculpt: sculpt.py
anchor:
  lon: -114.62190389
  lat: 32.71915444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000038cb76cfcba75cc04c5299620e5c4040d2fc31adcda75cc04c5299620e5c40409d5c9dadcda75cc058a42ebe0d5c40409da1b8e3cda75cc058a42ebe0d5c40409da1b8e3cda75cc01d0247020d5c4040ccf742b7cda75cc01d0247020d5c4040ccf742b7cda75cc0f41208e00b5c404038cb76cfcba75cc05f5331df0b5c404038cb76cfcba75cc04c5299620e5c4040
  bbox:
  - -114.6219415
  - 32.7191123
  - -114.6218146
  - 32.719189
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001628 — Caruthers House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front elevation from west)

1895/1906 one-and-a-half-story frame Bungaloid, asymmetrical massing irregular plan, main roof bellcast gable, other roofs primarily flat, shed dormer north face, oriel-like ventilator/window centred in front gable, banded multi-pane windows, exposed ornamentally cut roof joists under eaves, stucco walls, clapboard gables, shingle roof. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `7e065de3-4f5b-4eef-b5b2-3ab270adb336` v2, score 30.2, dist 9.8 m,
area 94.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest candidate 9.8 m, score 30.2, area 94.3 m2, east side of 2nd Ave matching front-from-west; 754 m2 merged candidate at 10.9 m rejected on size. Footprint likely main block only, smaller than expected for house: partial. Identity held. Margin vs next candidate score: 1.1.
Anchor = footprint ring vertex-mean (-114.62190389, 32.71915444), never the NRHP point
(-114.62203469699995, 32.719098718000055).

## Model / stages / palette / heights

1. Massing: modelled walls u -3.5..8.4 m (east), v -4.7..3.8 m (north) about the
   anchor, front west; bellcast front gable block, flat-roof side wing, shed dormer north, oriel gable window, exposed joist brackets.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): bellcast eave given a stepped flare, oriel ventilator/window projected from the front gable, flat-wing openings moved onto the modelled south wall, exposed cut joists extended under eaves, unevidenced chimney removed. Partial footprint remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 3.4 m / total 5.9 m: 1.5 story bellcast gable from sheet/photo; Overture height 4.4 m below ridge estimate, not used for total.
Palette WALL [0.85, 0.8, 0.71, 1], ROOF [0.44, 0.39, 0.35, 1], ACCENT [0.27, 0.29, 0.31, 1], texture stucco,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001628 (independent, az2-2 Yuma)

Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: Partial/main-block footprint omits much of the irregular 1.5-story house; flat-roof wing dominates over the bellcast front gable.
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001628-Text.txt / img/82001628-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001628.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Bellcast profile, oriel ventilator/window, banded multi-pane windows and ornamentally cut exposed joists are weak or absent; openings twist and a chimney is unevidenced. Stucco/clapboard-gable intent is plausible but not differentiated in render. Detail check fails on oriel/joist silhouette.

## Re-judge (stage-5, independent)

Final scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: Partial/main-block footprint omits much of the irregular 1.5-story house, so plan/placement remain held and the flat-roof wing still dominates.
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001628-Text.txt / img/82001628-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Asymmetrical massing and stucco palette are attempted and flat-wing openings moved onto the modelled wall, but the bellcast profile reads as a plain gable, the oriel ventilator/window and ornamentally cut exposed joists are not legible, and banded multi-pane windows render as bowties.
Regression check: Unevidenced chimney removed; stepped bellcast/oriel/joist additions are evidence-based, not complexity for its own sake, but panelization bowties regress opening regularity vs stage-3.
