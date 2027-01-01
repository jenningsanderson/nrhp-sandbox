---
nrhp_ref: 03000038
name: Limon Railroad Depot
state: colorado
county: lincoln
city: Limon
address: 897 First St.
gers_id: bce2cb64-65a7-4b7d-a9cd-f669ca86e07d
overture_version: 2
status: finished
held_reason: null
lon: -103.6877721
lat: 39.26021185
eave_height_m: 3.8
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000038.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000038.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000038
sculpt: sculpt.py
anchor:
  lon: -103.6877721
  lat: 39.26021185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000dfa3fe7a05ec59c07e26b15a4fa14340149a7f4f07ec59c03175fcbc4ea143408b7159e006ec59c0867fc7a64ba143407d35519500ec59c043705cc64da14340055e770401ec59c05aa6badb50a14340dfa3fe7a05ec59c07e26b15a4fa14340
  bbox:
  - -103.6879462
  - 39.2601212
  - -103.6875356
  - 39.2602801
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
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

# 03000038 — Limon Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Wood-frame I-plan depot approx 30x120ft 1-story, concrete foundation 44in brick veneer water table, hipped flared-eave green asphalt roof pyramidal ends, brick chimney+flues, 5-sided agent bay, irregular fenestration. Photo1 viewed: long low depot.

## Match decision

Chosen GERS `bce2cb64-65a7-4b7d-a9cd-f669ca86e07d` v2, candidate #0, score 51.0, dist 2.4 m,
area 362.8 m², name Chicago & Rock Island Depot, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 2.4m', "name-sim 0.53 'Chicago & Rock Island Depot'"].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-103.6877721, 39.26021185), never the NRHP point [-103.68765014399997, 39.26014492500008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.2×11.6 m block on footprint axes (u at 10.5°,
   front at +v), hip roof, eave 3.8 m / total 5.8 m.
2. Openings/features: 9 front bays, 1 floor(s), rect windows, central door;
   features: chimney,canopy.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.82, 0.78, 0.68, 1] roof [0.25, 0.4, 0.3, 1],
   texture wood/brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 03000038 Limon Railroad Depot

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 4, openings/bays 3.5, features 3, materials/color 4, footprint fit 4.5 (mean 3.80)
Verdict: PASS (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: 5-sided agent bay and flared/pyramidal eave ends absent; long low hipped massing, green roof and irregular bays otherwise match
footprintProblem: none
