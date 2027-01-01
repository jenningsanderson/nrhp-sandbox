---
nrhp_ref: '83003763'
name: Thief River Falls Public Library
state: minnesota
county: pennington
city: Thief River Falls
address: 102 N. Main Ave.
gers_id: 6d41fad4-c044-47dc-85fe-9e3c878436c2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.181228
lat: 48.1172640125
eave_height_m: 5.4
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003763.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003763.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003763
sculpt: sculpt.py
anchor:
  lon: -96.181228
  lat: 48.1172640125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000000828307970b58c01b1b704c050f48407c80eecb990b58c003d9a150050f4840a5ff9bcd990b58c08705ad76030f484004c01d4d9a0b58c01cc58377030f4840f89e364f9a0b58c05e3013a0010f4840cf7e49cf990b58c0ca703c9f010f4840c35d62d1990b58c0a16d90a4ff0e48407dff8b0c970b58c024f0879fff0e484000828307970b58c01b1b704c050f4840
  bbox:
  - -96.1812933
  - 48.117176
  - -96.1810931
  - 48.1173497
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 2.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn4 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003763 — Thief River Falls Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1914-15 Carnegie library, one-story Twin City tapestry brick, Bedford stone trim/base/sills/keystones, projecting entrance pavilion with double doors, leaded sidelights/transom, stone surround and 'public library' name plate, entrance stair flanked by two light standards, symmetrical three-part sash with leaded transoms front, shorter two-part sash other facades, modillioned cornice encircling, hipped roof (orig. metal tile-imitating shingles, now asphalt; later angled steel), small central cupola and rear chimney in photo. Section 7 + Photos viewed (front). Note: current public library building south is a different, larger building - explicitly rejected.

## Match decision

Chosen GERS `6d41fad4-c044-47dc-85fe-9e3c878436c2` v2, score 110.5, dist 0.0 m,
area 256.5 m², sources OpenStreetMap, Microsoft ML Buildings. score 110.5 point-in-footprint, name-sim 0.82 'Thief River Falls Carnegie Library', margin 80.6; footprint main block 19.2m N-S x 12.6m E-W plus west entrance pavilion protrusion, 256.5m2, Overture height 4.70m (low). Identity confident.
Anchor = footprint ring vertex-mean (-96.181228, 48.1172640125), never the NRHP point
(-96.18111554799998, 48.11723683300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 89.7°, U (-9.6, 9.6), V (-10.0, 4.9)), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, chimneys, porch/pavilion/steps, signage bands as documented; lettering not modelled.

Heights eave 5.4 m / total 7.7 m. Eave 5.4/total 7.7m from photo proportion (raised basement + tall one story + hip); Overture 4.70m appears low.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — pennington 83003763

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3/2.5/2/2/3.5 = 2.60
Verdict: HELD
Largest discrepancy: entrance portico/steps and brick/stone contrast not readable; green hip roof dominant
footprintProblem: none

Critique: Library mass/hip roof/chimney present. Detail: windows X-braced artifacts, regularity ok.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
