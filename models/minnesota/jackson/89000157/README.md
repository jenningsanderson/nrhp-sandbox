---
nrhp_ref: '89000157'
name: Church of the Sacred Heart (Catholic)
state: minnesota
county: jackson
city: Heron Lake
address: 9th St. and 4th Ave.
gers_id: a21c0047-4923-4672-b58f-2677d04996b7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.31711614
lat: 43.79486785
eave_height_m: 10.5
total_height_m: 23.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000157.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000157.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000157
sculpt: sculpt.py
anchor:
  lon: -95.31711614
  lat: 43.79486785
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000c4e347a151d457c000660811bae545404f74023f4fd457c03815a930b6e545406eb3c23e4bd457c09ac8714cbbe54540ce5fd7e54ad457c0128942cbbae54540f20de08849d457c05ed89aadbce54540fe14223b4ad457c0107dd2e4bde54540169fa7a649d457c00fed6305bfe54540cec133a149d457c0cee33098bfe54540e0432edd49d457c05c847357c0e5454010f6dcf849d457c07a5567b5c0e5454063224a204ad457c01a7b40eac0e545405da791964ad457c0a35e4b23c1e54540bc500a044bd457c079df9d21c1e54540f7add6894bd457c0d3b4d5f6c0e5454033af7ec74bd457c0a3a60293c0e54540a37ecd284cd457c044561234c1e545405445a79d50d457c0e2bcee63bbe54540c4e347a151d457c000660811bae54540
  bbox:
  - -95.3174823
  - 43.7946225
  - -95.3169882
  - 43.7949586
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn6 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000157 — Church of the Sacred Heart (Catholic)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1920-21 Neo-Baroque basilica-plan church, textured reddish-brown brick with gray stone detailing, ceramic tile roof, twin square three-stage bell towers flanking curvilinear facade parapet, open belfries with urns/keystones, copper octagonal caps + tall crosses, paired Ionic-column portico with curvilinear pediment/urns/medallions, tile mosaic, oval stained-glass window + Christ niche, side elevations 3 tall round-arch stained windows front half + 2 sanctuary, short bowed transepts with large round window, pilasters, NE two-storey hipped extension, conical apse roof, corbeled chimney. Photo p.1 viewed. 1951 rectory noncontributing, not modelled.

## Match decision

Chosen GERS `a21c0047-4923-4672-b58f-2677d04996b7` v2, score 90.0, dist 0.0 m,
area 726.5 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, dist 0.0m, area 726.5m2, margin 74.1; footprint axis NE, facade SW short edge, transept widening and rounded apse NE match plan.
Anchor = footprint ring vertex-mean (-95.31711614, 43.79486785), never the NRHP point
(-95.31739817499994, 43.794707739000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 40.5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 10.5 m / total 23.5 m from nomination form and
photo proportion. Gaps/inference: Curvilinear parapet/pediment simplified to stepped stone masses; mosaic/statue/urns as small masses; tower height from photo proportion. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — jackson 89000157

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 2/2/2/2/3 = 2.20
Verdict: HELD
Largest discrepancy: photo shows twin front towers; model has one tower - major silhouette error
footprintProblem: none

Critique: Nave/apse/transept footprint fit good; arched openings sparse, brick beige. Detail: crosses present.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
