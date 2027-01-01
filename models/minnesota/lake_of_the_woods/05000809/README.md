---
nrhp_ref: 05000809
name: Canadian National Railways Depot
state: minnesota
county: lake_of_the_woods
city: Baudette
address: 420 N. Main Ave.
gers_id: 2ba01e1e-ed4c-4752-a67a-cfdd9c03679b
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest 20.7m score 19.3'
lon: -94.6001497
lat: 48.71604425
eave_height_m: 4.3
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000809.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000809.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000809
sculpt: sculpt.py
anchor:
  lon: -94.6001497
  lat: 48.71604425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a23c98b965a657c0cc6fe2f5aa5b48407b1a8b016da657c0a5e83702a75b484081ddfafa6ba657c059cd29b7a35b4840a9ff07b364a657c08154d4aaa75b4840a23c98b965a657c0cc6fe2f5aa5b4840
  bbox:
  - -94.6004032
  - 48.7159337
  - -94.5998962
  - 48.7161548
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest 20.7m score 19.3'
  sculptor_agent: mn1 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000809 — Canadian National Railways Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 (5pp) read; Photos PDF west-end view viewed. 1923 cream brick/limestone depot 104x28.5ft, hipped roof, bracketed north eave, central cross-gable second story, pediments, office bay, water table, BAUDETTE end signs. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `2ba01e1e-ed4c-4752-a67a-cfdd9c03679b` v2, score 19.3, dist 20.7 m,
area 427.1 m², sources OpenStreetMap, Microsoft ML Buildings.
(assumptive, identity held): nearest candidate 20.7m, score 19.3,
427.1m2, 35.3x12.0m rectangle parallel to tracks; modelled at documented
31.7x8.7m centred in footprint (footprint includes platform/eaves, too-big).
Anchor = footprint ring vertex-mean (-94.6001497, 48.71604425), never the NRHP point
(-94.59961528899998, 48.71605713100007). Model centre offset CU=0.0 m, CV=0.0 m
from anchor in the u/v frame (u at 22.1°).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.7×8.7 m model on footprint axes
   (u at 22.1°), roof/tower/parapet massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/brackets/steps, signs as
   documented; lettering not modelled.

Heights eave 4.3 m / total 9.8 m — Eave 4.3m, upper-story ridge 9.8m from photo proportion; Overture height 4.5m is main eave only.
Palette WALL [0.76, 0.68, 0.55, 1], ROOF [0.3, 0.28, 0.27, 1], ACCENT [0.18, 0.19, 0.21, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm.

## Judge reviews

# Judge review — lake_of_the_woods 05000809

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3/2/2/2.5/2 = 2.30
Verdict: HELD
Largest discrepancy: footprint much larger than documented depot; platform/dock absorbed
footprintProblem: too-big

Critique: Central hip-roof depot mass readable; openings irregular, BAUDETTE signage absent. Detail: eaves/brackets weak.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
