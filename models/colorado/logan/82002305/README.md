---
nrhp_ref: 82002305
name: I and M Building
state: colorado
county: logan
city: Sterling
address: 223 Main St.
gers_id: 365ece78-ea44-425a-8661-b60248692356
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.20833673333334
lat: 40.62339323333333
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002305.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002305.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002305
sculpt: sculpt.py
anchor:
  lon: -103.20833673333334
  lat: 40.62339323333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000951a907351cd59c0077de9edcf4f4440b6b0b84956cd59c08d96033dd44f444048e81d5d5bcd59c05924dc1ac74f44402752f58656cd59c067ca98ccc24f4440fe34a44055cd59c047a57d18c64f4440951a907351cd59c0077de9edcf4f4440
  bbox:
  - -103.2087014
  - 40.6231323
  - -103.2080964
  - 40.6236645
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002305 — I and M Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; merged downtown-block footprint 1494m2; modelled documented 2-story block frontage. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

2-story brick/limestone Georgian Revival commercial, common-bond west/header-mosaic north brick, north facade 3 bays large square central bay flanking arch windows, storefronts. Photo1 viewed: long 2-story block. Footprint merged block.

## Match decision

Chosen GERS `365ece78-ea44-425a-8661-b60248692356` v1, candidate #0, score 90.0, dist 0.0 m,
area 1493.9 m², name None, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m'].
Footprint problem: merged downtown-block footprint 1494m2; modelled documented 2-story block frontage.
Anchor = footprint ring vertex-mean (-103.20833673333334, 40.62339323333333), never the NRHP point [-103.20815641199994, 40.623519679000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted 48×16 m block on footprint axes (u at 64.0°,
   front at +v), flat roof, eave 7.6 m / total 8.4 m.
2. Openings/features: 8 front bays, 2 floor(s), arch windows, central door;
   features: canopy.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.55, 0.3, 0.22, 1] roof [0.4, 0.38, 0.35, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 82002305 I and M Building

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 2.5, features 2, materials/color 3.5, footprint fit 2 (mean 2.70)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: storefronts, large square central bay with flanking arch windows and brick mosaic detail absent; merged downtown-block footprint
footprintProblem: too-big
