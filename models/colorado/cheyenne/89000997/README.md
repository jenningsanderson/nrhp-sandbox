---
nrhp_ref: 89000997
name: Cheyenne County Courthouse
state: colorado
county: cheyenne
city: Cheyenne Wells
address: 51 S. 1st St.
gers_id: cfb4d3fc-0735-4ebd-9ac8-2e237ab7c2de
overture_version: 2
status: finished
held_reason: null
lon: -102.34923565
lat: 38.82102345
eave_height_m: 8.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000997.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000997.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000997
sculpt: sculpt.py
anchor:
  lon: -102.34923565
  lat: 38.82102345
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000009080762c5b9659c09483d90418694340dda458245c9659c0a13193a81769434060fcd9345b9659c0aa7c748f11694340bc28d599569659c04fa10447136943403ed6427f579659c0edf6b41e196943409230c2ca579659c00ac270091b694340e9dfe46d5b9659c058ef26ae196943409080762c5b9659c09483d90418694340
  bbox:
  - -102.3493739
  - 38.8208484
  - -102.3490357
  - 38.8211376
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000997 — Cheyenne County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Georgian Revival courthouse, rectangular+rear addition, 2 stories+attic+basement, red brick/concrete brick, hipped wood-shingle roof, central south entrance pilasters, grouped windows, dormer. Photo1 viewed.

## Match decision

Chosen GERS `cfb4d3fc-0735-4ebd-9ac8-2e237ab7c2de` v2, candidate #0, score 115.0, dist 0.0 m,
area 648.2 m², name Cheyenne County Courthouse, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Cheyenne County Courthouse'"].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-102.34923565, 38.82102345), never the NRHP point [-102.34918681899995, 38.820957632000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.9×27.7 m block on footprint axes (u at 109.6°,
   front at +v), hip roof, eave 8.2 m / total 11.0 m.
2. Openings/features: 5 front bays, 2 floor(s), rect windows, central door;
   features: dormers,steps,chimney.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.52, 0.24, 0.19, 1] roof [0.3, 0.28, 0.3, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 89000997 Cheyenne County Courthouse

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 3, materials/color 4, footprint fit 4.5 (mean 3.60)
Verdict: PASS (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: near-square block and sparse grouped windows understate rectangular plan/rear addition and pilastered central entrance; dormer token-sized
footprintProblem: none
