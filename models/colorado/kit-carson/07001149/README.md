---
nrhp_ref: 07001149
name: Hudson, Sim, Motor Company
state: colorado
county: kit-carson
city: Burlington
address: 1332 Senter Ave.
gers_id: b669bc6a-44fa-40ec-83fd-c4dfd03d3d2a
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.26701205714286
lat: 39.304931800000006
eave_height_m: 5.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001149
sculpt: sculpt.py
anchor:
  lon: -102.26701205714286
  lat: 39.304931800000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000186bc9f4159159c0fc99305008a74340fc4685fb129159c09d63e53c08a743401a8e42ed129159c06480fa850da743401ca08f8d1b9159c058a42ebe0da74340fe6fdbad1b9159c04c7d6a0602a743404e226706169159c0b88f81e101a74340186bc9f4159159c0fc99305008a74340
  bbox:
  - -102.2673144
  - 39.3047449
  - -102.2667802
  - 39.3051069
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001149 — Hudson, Sim, Motor Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; merged/oversize footprint 1463m2 vs text 1219m2. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1-story rectangular 100x130ft motor co, concrete/brick/tile stucco, west flat roof east barrel roof asphalt, Senter facade irregular bays pilasters above parapet, display windows, showroom+service entrances, Deco fixtures. Photo1 viewed.

## Match decision

Chosen GERS `b669bc6a-44fa-40ec-83fd-c4dfd03d3d2a` v5, candidate #0, score 90.0, dist 0.0 m,
area 1463.2 m², name Frank's Cars, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Footprint problem: merged/oversize footprint 1463m2 vs text 1219m2.
Anchor = footprint ring vertex-mean (-102.26701205714286, 39.304931800000006), never the NRHP point [-102.26709825099994, 39.304891127000076].

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.6×30.5 m block on footprint axes (u at 25.1°,
   front at +v), flat roof, eave 5.4 m / total 6.2 m.
2. Openings/features: 6 front bays, 1 floor(s), rect windows, central door;
   features: canopy.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.85, 0.8, 0.7, 1] roof [0.45, 0.43, 0.4, 1],
   texture stucco. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 07001149 Hudson, Sim, Motor Company

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 2, features 2, materials/color 3.5, footprint fit 2.5 (mean 2.60)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: Deco pilasters rising above parapet, display windows/showroom entrances and east barrel roof absent; plain flat slab on oversize merged footprint
footprintProblem: too-big
