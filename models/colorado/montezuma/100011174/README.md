---
nrhp_ref: 100011174
name: Rock Springs Ranger Station
state: colorado
county: montezuma
city: Mesa Verde National Park
address: Wetherill Mesa Road
gers_id: 923fd67b-4878-473b-9efa-2ed675752f55
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.5459115
lat: 37.2161715
eave_height_m: 3.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011174
sculpt: sculpt.py
anchor:
  lon: -108.5459115
  lat: 37.2161715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000af2479aeef225bc0731074b4aa9b42401ac1c6f5ef225bc0a81dfe9aac9b4240a35c1abff0225bc054c37e4fac9b424038c0cc77f0225bc020b6f468aa9b4240af2479aeef225bc0731074b4aa9b4240
  bbox:
  - -108.545944
  - 37.216138
  - -108.545879
  - 37.216205
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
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

# 100011174 — Rock Springs Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence none digitized; ranger station. No judge scores claimed; awaiting independent judge.

## Evidence (none digitized; Section 7 read where digitized, photo sheet viewed where digitized)

No digitized nomination text retrieved; form inferred from building type (Rock Springs Ranger Station), footprint 6.6x4.4m and photo sheet where available. Inference flagged.

## Match decision

Chosen GERS `923fd67b-4878-473b-9efa-2ed675752f55` v4, score 58.8, dist 11.2 m,
area 29 m², sources Microsoft ML Buildings. score 58.8 dist 11.2m area 29m2 margin 58.8.
Anchor = footprint ring vertex-mean (-108.5459115, 37.2161715), never the NRHP point [-108.54607058071483, 37.21619506067022].

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.6×4.4 m block on footprint axes
   (u at 103.2°, front at +v), gable roof per nomination/photo.
2. Openings/features: 2 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; ranger station.

Heights eave 3.6 m / total 5.1 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone/wood walls [0.62, 0.52, 0.4, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 100011174 Rock Springs Ranger Station

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2/3/4 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: no digitized evidence; generic cabin with oversize openings
footprintProblem: none
