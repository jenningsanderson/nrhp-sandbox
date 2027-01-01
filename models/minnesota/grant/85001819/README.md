---
nrhp_ref: '85001819'
name: Roosevelt Hall
state: minnesota
county: grant
city: Barrett
address: Hawkins Ave.
gers_id: c2371004-8959-4648-8b7e-2f117d3cc957
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.88840563
lat: 45.9108129
eave_height_m: 5.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001819.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001819.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001819
sculpt: sculpt.py
anchor:
  lon: -95.88840563
  lat: 45.9108129
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000314dc752daf857c04d5b6d0f8cf446406e9ffaacd7f857c076d4e29d8df4464042ddf6f3dcf857c014eb54f99ef446403a2b5899dff857c0eb71df6a9df44640314dc752daf857c04d5b6d0f8cf44640
  bbox:
  - -95.8886474
  - 45.9105243
  - -95.8881638
  - 45.9111015
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 1.5
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn1 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001819 — Roosevelt Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed looking southeast. 1934 clapboard hall 42x110ft, gable roof, curvilinear front parapet, arched entry/overhang, paired front windows, six square balcony windows, nine-bay sides; 1978 rear plant. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `c2371004-8959-4648-8b7e-2f117d3cc957` v2, score 90.0, dist 0.0 m,
area 870.3 m², sources OpenStreetMap, Microsoft ML Buildings.
: point-in-footprint score 90.0, 870.3m2, 13.6x63.6m = hall + rear
1978 plant merged; hall modelled in NW 33.5m (centre offset CV=+15.0m
toward front from anchor), plant not modelled. Identity confident,
footprint merged/too-long.
Anchor = footprint ring vertex-mean (-95.88840563, 45.9108129), never the NRHP point
(-95.88850305399995, 45.910978654000075). Model centre offset CU=0.0 m, CV=15.0 m
from anchor in the u/v frame (u at 22.6°).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.8×33.5 m model on footprint axes
   (u at 22.6°), roof/tower/parapet massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/brackets/steps, signs as
   documented; lettering not modelled.

Heights eave 5.6 m / total 9.3 m — Eave 5.6m, ridge 8.8m, parapet top 9.3m from photo proportion vs 12.8m front; Overture 4.9m is merged-footprint mean.
Palette WALL [0.76, 0.72, 0.64, 1], ROOF [0.32, 0.29, 0.26, 1], ACCENT [0.2, 0.21, 0.23, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm.

## Judge reviews

# Judge review — grant 85001819

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 2.5/2/1.5/2.5/2.5 = 2.20
Verdict: HELD
Largest discrepancy: signature arched false-front and arched entry porch not readable in render; footprint merges hall+1978 plant
footprintProblem: too-big

Critique: Long gabled hall mass ok; openings tiny/sparse, wood siding generic. Detail: false-front arch is identity feature and must be fixed next round.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
