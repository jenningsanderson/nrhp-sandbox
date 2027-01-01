---
nrhp_ref: '83000923'
name: Norman County Courthouse
state: minnesota
county: norman
city: Ada
address: 16 E.3rd Ave.
gers_id: 39d91321-b0eb-4a61-9a0a-5b2fb41cb9eb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.5133885
lat: 47.2983762
eave_height_m: 8.5
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000923.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000923.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000923
sculpt: sculpt.py
anchor:
  lon: -96.5133885
  lat: 47.2983762
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000001f589fbcd92058c06149038937a6474052256f25e02058c09d0bc80336a64740f93bca77df2058c0e72b92c030a64740d685c4e2dc2058c09f1d705d31a64740bfa2b668dc2058c0d1f533ab2da647407295dd82db2058c09b9abae12da64740dd4bd015db2058c0a1cdbbfb2da64740ef2c8bd3da2058c0dc4191932ea64740d701c6e9da2058c00cac883f2fa64740844b2256da2058c0e25aed612fa64740d860866bda2058c0bec6890a30a647405b2b35d6d92058c02935c52d30a64740d2d16009da2058c0936fb6b931a64740cd73e904d92058c099d0c9f731a647401f589fbcd92058c06149038937a64740
  bbox:
  - -96.5136808
  - 47.2982687
  - -96.5132458
  - 47.2985698
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.5
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn5 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000923 — Norman County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1904 Romanesque red-brick courthouse (Omeyer and Thori): central tower with pyramid roof, gabled clock dormers and arcaded brickwork, slightly projecting entrance pavilion with parapeted gable, name plate, large arched window, four smaller windows behind a colonnade and entrance flanked by short columns, foliated carved stone, pyramid roofs with gabled dormers at the four corners, paired relief archways below roofline, second-story double-hung sash with transoms, first-story paired windows with arched transoms. Nomination photo looking south viewed.

## Match decision

Chosen GERS `39d91321-b0eb-4a61-9a0a-5b2fb41cb9eb` v2, score 46.4, dist 18.6 m,
area 687.9 m², sources OpenStreetMap. Top candidate, exact name 'Norman County Courthouse'; main block 30.0x19.2m in frame plus stepped rear (south) annex in footprint, modelled as a lower rear block. Sheriff's Office candidate to the south rejected (different named building).
Anchor = footprint ring vertex-mean (-96.5133885, 47.2983762), never the NRHP point
(-96.51308767599994, 47.29866533200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 10°, u -18.9..11.1 m, v -10.9..19.9 m about anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 8.5 m / total 19.0 m from nomination form, documented
dimensions and photo proportion. Gaps/inference: Rear annex form/height and side/rear bay rhythm inferred from footprint/photo; tower clock face is a disc, lettering not modelled. Unseen elevations
follow the documented rhythm. Mapillary not used — nomination evidence was sufficient.

## Judge reviews

# Judge review — norman 83000923

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 2.5/2/2.5/2/3 = 2.40
Verdict: HELD
Largest discrepancy: central clock tower height/form missing; corner turrets crude pyramids
footprintProblem: none

Critique: Courthouse mass/turrets hinted; arched entry/bays sparse, brick beige. Detail: clock/signage absent.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
