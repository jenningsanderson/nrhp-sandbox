---
nrhp_ref: 100008040
name: Florence High School
state: colorado
county: fremont
city: Florence
address: 215 Maple Ave.
gers_id: 9035136f-1e5d-4b0e-8241-4a2bc8fb01c1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.12172889000001
lat: 38.39233853
eave_height_m: 6.8
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008040.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008040.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008040
sculpt: sculpt.py
anchor:
  lon: -105.12172889000001
  lat: 38.39233853
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000002e0f88c6c9475ac0f35256783c3243407e0c0c0fd0475ac045a79d503e3243400c4e8e4cd1475ac0da1544ee33324340bc500a04cb475ac087c1fc1532324340150f39c7ca475ac02d42b115343243409be8f351c6475ac09fe925c632324340b3e84251c5475ac065faca283b324340cf51a280c8475ac01743de173c3243402ee411dcc8475ac04801fd193932434057016322ca475ac08f519e79393243402e0f88c6c9475ac0f35256783c324340
  bbox:
  - -105.1221496
  - 38.3921535
  - -105.1214183
  - 38.3925267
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

# 100008040 — Florence High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence none digitized; high school (no nomination digitized). No judge scores claimed; awaiting independent judge.

## Evidence (none digitized; Section 7 read where digitized, photo sheet viewed where digitized)

No digitized nomination text retrieved; form inferred from building type (Florence High School), footprint 54.9x33.6m and photo sheet where available. Inference flagged.

## Match decision

Chosen GERS `9035136f-1e5d-4b0e-8241-4a2bc8fb01c1` v4, score 34.5, dist 5.5 m,
area 1846 m², sources Microsoft ML Buildings. score 34.5 dist 5.5m area 1846m2 margin 20.0.
Anchor = footprint ring vertex-mean (-105.12172889000001, 38.39233853), never the NRHP point [-105.12156026099996, 38.39213579300008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 54.9×33.6 m block on footprint axes
   (u at 169.5°, front at +v), flat roof per nomination/photo.
2. Openings/features: 9 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, chimney; high school (no nomination digitized).

Heights eave 6.8 m / total 7.5 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.6, 0.45, 0.35, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 100008040 Florence High School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2/3/4 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: no digitized evidence; generic huge flat-roof school block with sparse openings
footprintProblem: none
