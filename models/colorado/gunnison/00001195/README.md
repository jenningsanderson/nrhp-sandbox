---
nrhp_ref: 00001195
name: Rimrock School
state: colorado
county: gunnison
city: Sapinero
address: Cty. Rd. 24
gers_id: cbe88797-f026-475f-9b5f-2526b8bfd2df
overture_version: 3
status: finished
held_reason: null
lon: -107.485235
lat: 38.389189
eave_height_m: 3.6
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001195.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001195.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001195
sculpt: sculpt.py
anchor:
  lon: -107.485235
  lat: 38.389189
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bdab1e300fdf5ac04704e3e0d2314340bdab1e300fdf5ac03df20703cf314340354415fe0cdf5ac03df20703cf314340354415fe0cdf5ac04704e3e0d2314340bdab1e300fdf5ac04704e3e0d2314340
  bbox:
  - -107.485302
  - 38.38913
  - -107.485168
  - 38.389248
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

# 00001195 — Rimrock School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; entry porch, chimney. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The circa 1920 school building is a one-story wood frame rural schoolhouse sited on a southwest facing slope overlooking the ranch lands and meadows of the Cimarron River Valley. It has a hipped roof with an approximately 20' long ridge oriented north to south. A narrow brick chimney penetrates the eastern slope of the roof. The foundation is of formed, large aggregate concrete. The school faces south and has a rectangular plan, measuring approximately 39' north to south and 29' east to west. Within this footprint, at the southeast corner there is an inset open entry porch, measuring approximately 7' x 8'.

## Match decision

Chosen GERS `cbe88797-f026-475f-9b5f-2526b8bfd2df` v3, score 90.0, dist 0.0 m,
area 153 m², sources Microsoft ML Buildings. score 90.0 dist 0.0m area 153m2 margin 90.0.
Anchor = footprint ring vertex-mean (-107.485235, 38.389189), never the NRHP point [-107.48527850399995, 38.38923036700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0×11.7 m block on footprint axes
   (u at 90.0°, front at +v), hip roof per nomination/photo.
2. Openings/features: 4 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney; entry porch, chimney.

Heights eave 3.6 m / total 7.1 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.9, 0.88, 0.82, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 00001195 Rimrock School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3.5/3/3/4/4.5 = 3.60 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: PASS (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: inset southeast entry porch barely reads and chimney oversized vs photo
footprintProblem: none
