---
nrhp_ref: 79000617
name: Hart, Wilson A., House
state: colorado
county: otero
city: La Junta
address: 802 Raton Ave.
gers_id: 4fecde55-d13d-4d5f-b36b-63346d1c42e3
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.542045225
lat: 37.98075245
eave_height_m: 6.8
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000617.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000617.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000617
sculpt: sculpt.py
anchor:
  lon: -103.542045225
  lat: 37.98075245
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dc10e335afe259c0a7c013c48afd42408d672b8ab2e259c0d744b0bb8afd42403969d086b2e259c026789ed387fd42405372f332afe259c0f6f301dc87fd4240dc10e335afe259c0a7c013c48afd4240
  bbox:
  - -103.5421472
  - 37.9807076
  - -103.5419433
  - 37.9807973
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000617 — Hart, Wilson A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; cross gables, porch mansard. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Hart House is a single detached structure with two stories. The building materials are stone, brick, and wood, used to provide support, sheathing, and decoration. The house plan is a hipped roof center with wings extending in four directions. The north, south, and east wings end in gables, while the west wing has a low, hipped roof. Each gable has a return with plain projecting verges and pierced-board friezes. The stone, brick, and wood are used in an interesting combination.

## Match decision

Chosen GERS `4fecde55-d13d-4d5f-b36b-63346d1c42e3` v4, score 37.0, dist 3.0 m,
area 176 m², sources OpenStreetMap, Microsoft ML Buildings. score 37.0 dist 3.0m area 176m2 margin 3.9.
Anchor = footprint ring vertex-mean (-103.542045225, 37.98075245), never the NRHP point [-103.54191419099999, 37.98069505800004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.8×9.8 m block on footprint axes
   (u at 0.4°, front at +v), hip roof per nomination/photo.
2. Openings/features: 5 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; cross gables, porch mansard.

Heights eave 6.8 m / total 9.7 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick/shingle walls [0.55, 0.3, 0.22, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 79000617 Hart, Wilson A., House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/3/4 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: cross-gabled wings in four directions and porch collapsed into single hip-roof block
footprintProblem: none
