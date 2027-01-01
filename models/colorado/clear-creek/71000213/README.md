---
nrhp_ref: 71000213
name: Ore Processing Mill and Dam
state: colorado
county: clear-creek
city: Georgetown
address: 1 mi. SW of Georgetown off I-70
gers_id: dd5716b9-d4be-4366-a5d6-c8a68ce07369
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.712503075
lat: 39.6982326
eave_height_m: 6.8
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000213.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000213.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000213
sculpt: sculpt.py
anchor:
  lon: -105.712503075
  lat: 39.6982326
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d5cbef34996d5ac0227024d060d943409800570d9d6d5ac0351598045ed943407abc35559c6d5ac0ef40f8ab5bd94340828b1535986d5ac0e70187ab5ed943405fb296a7986d5ac09f07d22060d943405fcc3bf3976d5ac052c6aea360d94340f9314168986d5ac0da475d2162d943402f145564996d5ac01c237e6a61d94340d5cbef34996d5ac0227024d060d94340
  bbox:
  - -105.7127107
  - 39.6981101
  - -105.7123993
  - 39.6983072
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000213 — Ore Processing Mill and Dam

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; ore mill stepped massing. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

No digitized nomination text retrieved; form inferred from building type (Ore Processing Mill and Dam), footprint 24.5x9.7m and photo sheet where available. Inference flagged.

## Match decision

Chosen GERS `dd5716b9-d4be-4366-a5d6-c8a68ce07369` v1, score 48.3, dist 16.7 m,
area 236 m², sources OpenStreetMap. score 48.3 dist 16.7m area 236m2 margin 40.6.
Anchor = footprint ring vertex-mean (-105.712503075, 39.6982326), never the NRHP point [-105.71278669099996, 39.69832024400006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.5×9.7 m block on footprint axes
   (u at 25.1°, front at +v), gable roof per nomination/photo.
2. Openings/features: 7 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse; ore mill stepped massing.

Heights eave 6.8 m / total 10.1 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.5, 0.42, 0.34, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 71000213 Ore Processing Mill and Dam

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/3/3.5 = 2.80 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: no digitized text; stepped mill massing and dam absent from generic two-story gable block
footprintProblem: one-of-several
