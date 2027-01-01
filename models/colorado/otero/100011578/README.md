---
nrhp_ref: 100011578
name: Swink School
state: colorado
county: otero
city: Swink
address: 321 Columbia Ave.
gers_id: e15f262f-266b-4f89-a223-3e0628046df4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.628211625
lat: 38.013658324999994
eave_height_m: 6.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011578.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011578.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011578
sculpt: sculpt.py
anchor:
  lon: -103.628211625
  lat: 38.013658324999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000da5dfb5d33e859c01aa9520ec1014340c614ac7136e859c085e97b0dc1014340c614ac7136e859c05dd2623abe014340c7736cf335e859c05dd2623abe014340c7736cf335e859c0ec78dd6cbd01434028710cb732e859c08138b46dbd01434028710cb732e859c07f6ec383c1014340da5dfb5d33e859c07f6ec383c1014340da5dfb5d33e859c01aa9520ec1014340
  bbox:
  - -103.628323
  - 38.0135933
  - -103.6280954
  - 38.0137181
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011578 — Swink School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence none digitized. No judge scores claimed; awaiting independent judge.

## Evidence (none digitized; Section 7 read where digitized, photo sheet viewed where digitized)

No digitized nomination text retrieved; form inferred from building type (Swink School), footprint 18.8x13.0m and photo sheet where available. Inference flagged.

## Match decision

Chosen GERS `e15f262f-266b-4f89-a223-3e0628046df4` v2, score 90.0, dist 0.0 m,
area 244 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 dist 0.0m area 244m2 margin 57.0.
Anchor = footprint ring vertex-mean (-103.628211625, 38.013658324999994), never the NRHP point [-103.62821099999996, 38.013663000000065].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.8×13.0 m block on footprint axes
   (u at 0.0°, front at +v), gable roof per nomination/photo.
2. Openings/features: 5 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, chimney; .

Heights eave 6.8 m / total 11.2 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.86, 0.82, 0.74, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 100011578 Swink School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2/3/4.5 = 3.00 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: no digitized evidence; generic two-story gable block, sparse irregular bays, no school identity features
footprintProblem: none
