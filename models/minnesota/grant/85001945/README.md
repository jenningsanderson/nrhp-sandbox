---
nrhp_ref: '85001945'
name: Grant County Courthouse
state: minnesota
county: grant
city: Elbow Lake
address: 10 2nd St. NE
gers_id: e145d986-fb75-4e40-a65d-83a0a85666a9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.97677061
lat: 45.99488981
eave_height_m: 13.0
total_height_m: 31.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001945.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001945.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001945
sculpt: sculpt.py
anchor:
  lon: -95.97677061
  lat: 45.99488981
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000050148d5a86fe57c073fd71b158ff46408b2c3eaa86fe57c0df3d9bb058ff4640d90ea1a586fe57c027f6d03e56ff464068565b5686fe57c0bcb5a73f56ff46404af8945286fe57c02e77c13b54ff4640ee4c576680fe57c0b72cba5054ff46400cab1d6a80fe57c0456ba05456ff464035e5af3580fe57c0da2a775556ff46401ea3e13980fe57c0917241c758ff4640f4684f6e80fe57c0fcb26ac658ff4640dc26817280fe57c0d718cffb5aff4640992e1fa482fe57c09c5c42f45aff46408e0d38a682fe57c089bd06335cff464069a44a3984fe57c07880272d5cff464075c5313784fe57c08a1f63ee5aff464038d2be5e86fe57c04f63d6e65aff464050148d5a86fe57c073fd71b158ff4640
  bbox:
  - -95.9769693
  - 45.9947581
  - -95.9765753
  - 45.9950012
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.5
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn1 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001945 — Grant County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read; Photos PDF front/historic views viewed. 1905 brownstone courthouse 97x75x102ft, five bays, hipped slate roof, two-story tower/cupola with bullseye level, ribbed dome, lantern; projecting central bay, porch, globes, pedimented dormer. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `e145d986-fb75-4e40-a65d-83a0a85666a9` v2, score 115.0, dist 0.0 m,
area 685.5 m², sources OpenStreetMap, Microsoft ML Buildings.
: point-in-footprint + exact name, score 115.0, 685.5m2, outline
30.5x26.9m incl. projecting bays vs documented 29.6x22.9m main block.
Anchor = footprint ring vertex-mean (-95.97677061, 45.99488981), never the NRHP point
(-95.97681092399995, 45.99493893700003). Model centre offset CU=0.0 m, CV=-1.1 m
from anchor in the u/v frame (u at 0.0°).

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.6×22.9 m model on footprint axes
   (u at 0.0°), roof/tower/parapet massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/brackets/steps, signs as
   documented; lettering not modelled.

Heights eave 13.0 m / total 31.1 m — Documented total 102ft=31.1m; eave 13.0m, roof top ~16.8m, tower levels from photo proportion.
Palette WALL [0.46, 0.33, 0.25, 1], ROOF [0.36, 0.39, 0.43, 1], ACCENT [0.18, 0.2, 0.24, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm.

## Judge reviews

# Judge review — grant 85001945

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3/2/2.5/2.5/3.5 = 2.70
Verdict: HELD
Largest discrepancy: cupola/clock tower squat and openings far sparser than 3-story courthouse facades
footprintProblem: none

Critique: Hip roof and central tower present; pediments/portico weak, stone/brick rendered beige. Detail: tower is cupola not spire, correctly not a statue; window regularity poor.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
