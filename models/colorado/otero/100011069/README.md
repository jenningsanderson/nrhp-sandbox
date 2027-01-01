---
nrhp_ref: 100011069
name: Manzanola United Methodist Church (MUMC)
state: colorado
county: otero
city: Manzanola
address: 115 Park Street
gers_id: 2d6783ac-1640-4029-b569-ffabbede4e6f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.86695305
lat: 38.106677425
eave_height_m: 3.6
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011069.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011069.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011069
sculpt: sculpt.py
anchor:
  lon: -103.86695305
  lat: 38.106677425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000928a10687af759c0dfb2f96ea90d4340793f6ebf7cf759c0d246bfc7aa0d4340ddea39e97df759c09f45a5c7a50d4340f635dc917bf759c017f2086ea40d4340928a10687af759c0dfb2f96ea90d4340
  bbox:
  - -103.86706
  - 38.1065805
  - -103.8668461
  - 38.1067743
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

# 100011069 — Manzanola United Methodist Church (MUMC)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence none digitized. No judge scores claimed; awaiting independent judge.

## Evidence (none digitized; Section 7 read where digitized, photo sheet viewed where digitized)

No digitized nomination text retrieved; form inferred from building type (Manzanola United Methodist Church (MUMC)), footprint 18.0x13.3m and photo sheet where available. Inference flagged.

## Match decision

Chosen GERS `2d6783ac-1640-4029-b569-ffabbede4e6f` v4, score 90.0, dist 0.0 m,
area 241 m², sources Microsoft ML Buildings. score 90.0 dist 0.0m area 241m2 margin 80.7.
Anchor = footprint ring vertex-mean (-103.86695305, 38.106677425), never the NRHP point [-103.86699299999998, 38.10667500000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.0×13.3 m block on footprint axes
   (u at 69.8°, front at +v), gable roof per nomination/photo.
2. Openings/features: 5 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; .

Heights eave 3.6 m / total 8.1 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.86, 0.82, 0.74, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 100011069 Manzanola United Methodist Church (MUMC)

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2/3/4.5 = 3.00 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: no digitized evidence; generic gable block with detached floating cross and irregular openings
footprintProblem: none
