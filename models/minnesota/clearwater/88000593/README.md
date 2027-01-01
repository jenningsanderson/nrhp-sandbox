---
nrhp_ref: '88000593'
name: Gran Evangelical Lutheran Church
state: minnesota
county: clearwater
city: Bagley
address: CR 92 and CH 20
gers_id: 9c1ad620-630c-43df-8c84-81b12f574b29
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: sole candidate 80.1m away, score 0'
lon: -95.4842645
lat: 47.5427425
eave_height_m: 2.9
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000593.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000593.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000593
sculpt: sculpt.py
anchor:
  lon: -95.4842645
  lat: 47.5427425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000957d5704ffde57c064cdc82077c54740fb90b75cfdde57c064cdc82077c54740fb90b75cfdde57c0d3d85e0b7ac54740957d5704ffde57c0d3d85e0b7ac54740957d5704ffde57c064cdc82077c54740
  bbox:
  - -95.484315
  - 47.542698
  - -95.484214
  - 47.542787
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: sole candidate 80.1m away, score 0'
  sculptor_agent: mn1 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000593 — Gran Evangelical Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed looking north. 1897 log church 20x25ft, fieldstone foundation + east chimney, wood-shingle gable roof, north double door/boarded transom, boarded windows. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `9c1ad620-630c-43df-8c84-81b12f574b29` v4, score 0.0, dist 80.1 m,
area 75.2 m², sources Microsoft ML Buildings.
(identity held): sole candidate 80.1m SE of NRHP point (road-junction
point), score 0.0, ML footprint 75.2m2 axis-aligned 7.6x9.8m = church plan
proportions inflated ~1.27x; no other building candidate nearby. Modelled
at documented 6.1x7.6m centred in footprint; footprint judged too-big.
Anchor = footprint ring vertex-mean (-95.4842645, 47.5427425), never the NRHP point
(-95.48489446099995, 47.54339163100008). Model centre offset CU=0.0 m, CV=0.0 m
from anchor in the u/v frame (u at 0.0°).

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.1×7.6 m model on footprint axes
   (u at 0.0°), roof/tower/parapet massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/brackets/steps, signs as
   documented; lettering not modelled.

Heights eave 2.9 m / total 5.1 m — Eave 2.9m/ridge 5.1m from photo proportion vs 6.1m gable width; no Overture height.
Palette WALL [0.42, 0.33, 0.24, 1], ROOF [0.36, 0.32, 0.27, 1], ACCENT [0.3, 0.24, 0.18, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm.

## Judge reviews

# Judge review — clearwater 88000593

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3/2/2/2/2 = 2.20
Verdict: HELD
Largest discrepancy: sole candidate 80.1m away; identity/footprint unproven and log walls rendered plain beige
footprintProblem: unsure-match
leaveOffMap: identity unproven - sole candidate 80.1m from NRHP point

Critique: Gable mass and stone chimney present; log texture, window rhythm and entry absent. Regression/detail: windows regular but far too sparse; chimney form ok, no signage expected.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
