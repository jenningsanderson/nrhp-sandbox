---
nrhp_ref: 04000019
name: Union Pacific Railroad Julesburg Depot
state: colorado
county: sedgwick
city: Julesburg
address: 210 W. First St.
gers_id: 5708ec5a-95e9-4ab7-b0cc-fa2867c3cab9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.26365898
lat: 40.98555158
eave_height_m: 4.4
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000019.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000019.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000019
sculpt: sculpt.py
anchor:
  lon: -102.26365898
  lat: 40.98555158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000098f90e7ee29059c0cfccddf8247e444063e9e85de19059c083f34eaa227e4440fb78e8bbdb9059c08c135fed287e44406529a3dbdc9059c0d8eced3b2b7e444098f90e7ee29059c0cfccddf8247e4440
  bbox:
  - -102.263824
  - 40.9854329
  - -102.2634115
  - 40.9856944
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000019 — Union Pacific Railroad Julesburg Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Rectangular depot beige brick red below water table, gable wood-shake roof stepping over baggage, brick ridge chimney, pedimented parapet entries terra-cotta crest, tripartite agent bay, multi-light sash/doors. Photo1 viewed: long gable depot.

## Match decision

Chosen GERS `5708ec5a-95e9-4ab7-b0cc-fa2867c3cab9` v2, candidate #0, score 90.0, dist 0.0 m,
area 349.0 m², name The Depot Museum, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-102.26365898, 40.98555158), never the NRHP point [-102.26366131399999, 40.985559935000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.9×9.7 m block on footprint axes (u at 36.1°,
   front at +v), gable roof, eave 4.4 m / total 6.6 m.
2. Openings/features: 7 front bays, 1 floor(s), rect windows, central door;
   features: chimney,canopy.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.78, 0.64, 0.46, 1] roof [0.4, 0.32, 0.25, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 04000019 Union Pacific Railroad Julesburg Depot

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 2.5, features 2, materials/color 3.5, footprint fit 4.5 (mean 3.10)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: stepped gable roof, pedimented parapet entries with terra-cotta crest and tripartite agent bay absent; roof reads flat/shed and windows tiny/sparse
footprintProblem: none
