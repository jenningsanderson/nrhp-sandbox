---
nrhp_ref: '83000941'
name: Red Lake County Courthouse
state: minnesota
county: red_lake
city: Red Lake Falls
address: 124 Langevin
gers_id: 7d3a1172-3dc6-439e-907a-2e8e91b2c56e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.27427
lat: 47.88490735
eave_height_m: 9.0
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000941.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000941.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000941
sculpt: sculpt.py
anchor:
  lon: -96.27427
  lat: 47.88490735
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000243e1cc98a1158c0f3b7f3b347f14740f80b87ef8e1158c04cb5053a49f14740ece4677e901158c07f85cc9541f147401717fd578c1158c02788ba0f40f14740243e1cc98a1158c0f3b7f3b347f14740
  bbox:
  - -96.2744442
  - 47.8847675
  - -96.2740958
  - 47.8850472
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn1 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000941 — Red Lake County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read; Photos PDF front view viewed. 1910 Beaux Arts patterned brick/buff stone, central + corner pavilions with drums/finials, hipped roof, balustraded central platform (dome removed), semicircular dormers, pedimented front pavilion, arched entry/window, symmetrical double-hung windows. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `7d3a1172-3dc6-439e-907a-2e8e91b2c56e` v2, score 25.0, dist 97.9 m,
area 528.3 m², sources OpenStreetMap, Microsoft ML Buildings.
: exact-name candidate 97.9m NE of NRHP point, score 25.0, 528.3m2,
19.6x26.7m rectangle, height 9.1m; nearest St Joseph's School (37.1m,
1025m2) and county agency/social-services buildings explicitly rejected by
name/size convergence. Anchor = footprint ring vertex-mean.
Anchor = footprint ring vertex-mean (-96.27427, 47.88490735), never the NRHP point
(-96.27560681499995, 47.88441020800008). Model centre offset CU=0.0 m, CV=0.0 m
from anchor in the u/v frame (u at 74.6°).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.7×19.6 m model on footprint axes
   (u at 74.6°), roof/tower/parapet massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/brackets/steps, signs as
   documented; lettering not modelled.

Heights eave 9.0 m / total 12.6 m — Eave 9.0m (Overture height 9.1m corroborates), platform/finials to 12.6m from photo proportion.
Palette WALL [0.47, 0.29, 0.23, 1], ROOF [0.55, 0.58, 0.55, 1], ACCENT [0.16, 0.18, 0.22, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm.

## Judge reviews

# Judge review — red_lake 83000941

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3/2/2/2/3 = 2.40
Verdict: HELD
Largest discrepancy: front pediment/portico and regular arched bays not readable; brick rendered beige
footprintProblem: none

Critique: Hip roof/corner pavilions present but crude. Detail: corner caps over-modelled vs photo; windows sparse.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
