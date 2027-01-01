---
nrhp_ref: '84000236'
name: Congregational Church of Ada
state: minnesota
county: norman
city: Ada
address: E. 2nd Ave. and 1st St.
gers_id: ae38614a-c8d4-40c0-a24b-423938c85e26
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.5124331
lat: 47.2982612
eave_height_m: 4.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000236
sculpt: sculpt.py
anchor:
  lon: -96.5124331
  lat: 47.2982612
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004a1cc3adcc2058c0e97fb9162da6474032ace28dcc2058c05b5540eb2ba64740f9742b3ac82058c084e85ac52ca6474040aec387c82058c041bf4a992fa647409757aeb7cd2058c0dc4191932ea6474032ee618acd2058c0ad951aeb2ca647404a1cc3adcc2058c0e97fb9162da64740
  bbox:
  - -96.512556
  - 47.2982153
  - -96.5122209
  - 47.2983276
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn5 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000236 — Congregational Church of Ada

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1900 Craftsman/Queen Anne shingle-and-cream-brick church on raised basement, second story in steeply gabled roof extending down to first-floor window tops; square crenelated southwest tower with Queen Anne belfry (arched louvered openings in eight sides) and domical roof, paired wooden doors in pointed-arched brick portal with projecting overdoor on paired knee-braces, triple rectangular windows between heavy brick pilaster/buttresses on each side, massive pointed-arched front window in rustic-shingled gable, five hipped dormers plus a shed dormer, polygonal rear apse, tall brick chimney at northeast corner, small brick southeast addition. Nomination photo looking northeast viewed.

## Match decision

Chosen GERS `ae38614a-c8d4-40c0-a24b-423938c85e26` v4, score 34.2, dist 5.8 m,
area 218.7 m², sources Microsoft ML Buildings. Score 34.2, dist 5.8m, area 218.7m2; margin only 6.4 over a similar unnamed building to the east (27.8, 12.2m), rejected: published coordinates for the church (47.2982667,-96.5123417) fall on this candidate's centroid and its ML height (6.45m) fits the steep roof/tower better than the neighbour's 4.89m. Identity held flag: margin is small and the ML footprint's southwest notch is interpreted as the tower set at the nave's southwest corner with the front gable bay projecting west on the north side.
Anchor = footprint ring vertex-mean (-96.5124331, 47.2982612), never the NRHP point
(-96.51218373499995, 47.29819573300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 8°, u -8.6..15.6 m, v -4.5..5.2 m about anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 4.2 m / total 13.0 m from nomination form, documented
dimensions and photo proportion. Gaps/inference: Footprint notch interpretation (see match), apse/addition compressed inside footprint east end, dormer split 3 south/2 north + shed inferred. Unseen elevations
follow the documented rhythm. Mapillary not used — nomination evidence was sufficient.

## Judge reviews

# Judge review — norman 84000236

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3/2.5/2.5/2/3 = 2.60
Verdict: HELD
Largest discrepancy: crenellated tower and Gothic arched windows weak
footprintProblem: none

Critique: Steep nave roof/tower/dormers present. Detail: cross/finial present, tower cap form wrong.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
