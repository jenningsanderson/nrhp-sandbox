---
nrhp_ref: '82003034'
name: Canadian National Depot
state: minnesota
county: roseau
city: Warroad
address: 121 Main Ave. N.E.
gers_id: 2b96050c-ed4d-418a-883c-2bdfd30242ac
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.3182919
lat: 48.9064117
eave_height_m: 3.7
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003034.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003034.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003034
sculpt: sculpt.py
anchor:
  lon: -95.3182919
  lat: 48.9064117
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cf04d4e55ed457c0efe53e390a74484004f8b88061d457c00deb7c2e0974484011c64fe35ed457c07ecbf7e7fd734840ddd26a485cd457c0f58590f3fe734840cf04d4e55ed457c0efe53e390a744840
  bbox:
  - -95.3184511
  - 48.9061861
  - -95.3181325
  - 48.906562
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn5 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003034 — Canadian National Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1914 Canadian National (Canadian Northern) depot, rectangular brick approx. 115x27ft: two-story central portion with combination gable-hip roof (stationmaster's quarters above, ticket/railroad offices below), one-story waiting-room and baggage-room extensions to either side, broad hipped canopy roof on large open brackets on stone impost blocks sheltering the entire perimeter, original sash and doors, asphalt-composition shingle roof; now Warroad City Hall/offices. Nomination photo viewed (central gable, chimney, bracketed canopy, baggage door).

## Match decision

Chosen GERS `2b96050c-ed4d-418a-883c-2bdfd30242ac` v1, score 31.5, dist 8.5 m,
area 487.4 m², sources OpenStreetMap. Score 31.5, dist 8.5m, area 487.4m2, name 'Warroad City Office' - the depot's documented current use as city offices/hall, confirming identity despite score below 34; assumptive flag per brief. Footprint 12.9x39.8m exceeds the 27x115ft (8.2x35m) walls because it captures the perimeter canopy roof; walls modelled inset within it. Marvin Home Center candidate (3627m2) rejected as oversize/wrong building.
Anchor = footprint ring vertex-mean (-95.3182919, 48.9064117), never the NRHP point
(-95.31849528899994, 48.90636515500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 16°, u -7.6..5.3 m, v -24.0..16.0 m about anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 3.7 m / total 9.0 m from nomination form, documented
dimensions and photo proportion. Gaps/inference: Canopy-vs-wall footprint split inferred, bracket count/door positions from photo, brick colour from B/W photo and type. Unseen elevations
follow the documented rhythm. Mapillary not used — nomination evidence was sufficient.

## Judge reviews

# Judge review — roseau 82003034

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 2.5/2/2/2/3 = 2.30
Verdict: HELD
Largest discrepancy: sprawling hip roof planes confused; platform canopy/brackets weak
footprintProblem: none

Critique: Depot long mass/central gable hinted. Detail: openings sparse/irregular.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
