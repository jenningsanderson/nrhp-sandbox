---
nrhp_ref: '85001770'
name: Dawson Carnegie Library
state: minnesota
county: lac_qui_parle
city: Dawson
address: 677 Pine St.
gers_id: cd9c7dc7-2792-4096-b4cb-a7fa207dcb25
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.05568945
lat: 44.9287015
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001770.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001770.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001770
sculpt: sculpt.py
anchor:
  lon: -96.05568945
  lat: 44.9287015
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a91a18d4920358c053a1702cde764640765e190a8e0358c08e2feb0fde7646401123df008e0358c0b09d3935e176464044dfddca920358c0750fbf51e1764640a91a18d4920358c053a1702cde764640
  bbox:
  - -96.0558367
  - 44.9286518
  - -96.0555422
  - 44.9287512
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001770 — Dawson Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

1917-18 one-story Classical Revival Carnegie library, hipped asphalt roof, brown brick with gray limestone trim, seven-bay main facade, central pediment on limestone Ionic columns, recessed double-leaf entrance with transom/sidelights, rectangular windows between brick pilasters, raised basement windows. Front north (photo looking south).

## Match decision

Chosen GERS `cd9c7dc7-2792-4096-b4cb-a7fa207dcb25` v4, score 35.4, dist 4.6 m,
area 246.4 m², sources Microsoft ML Buildings. score 35.4 dist 4.6m, margin 11.8; 23.2x11.0m fits seven-bay library. Identity confident (nearest, road/address convergence).
Anchor = footprint ring vertex-mean (-96.05568945, 44.92870150), never the NRHP point
(-96.05589275699998, 44.92874001900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.2×11.0 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 4.6 m / total 6.8 m from nomination form and
photo proportion. Gaps/inference: Pediment simplified prism; lettering not modelled. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — lac_qui_parle 85001770

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/3.5/2.5/3/4 = 3.30
Verdict: HELD
Largest discrepancy: central pediment/Ionic portico degenerate and barely readable in render; pilasters and raised-basement windows missing
footprintProblem: none

Critique: One-story seven-bay mass, hipped roof, central door and regular rectangular windows match photo; brown brick is too tan. Fix portico geometry first. Detail: windows regular, no chimney/dormer invented, pediment silhouette is the failure.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
