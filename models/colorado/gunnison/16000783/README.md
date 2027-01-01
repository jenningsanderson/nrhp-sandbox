---
nrhp_ref: 16000783
name: Marble Jailhouse
state: colorado
county: gunnison
city: Marble
address: 209 E. State St.
gers_id: 33fe13f4-f125-4469-b197-b22a989084dd
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.18491374999999
lat: 39.071392525
eave_height_m: 3.6
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000783.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000783.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000783
sculpt: sculpt.py
anchor:
  lon: -107.18491374999999
  lat: 39.071392525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a5ec3e11d5cb5ac06a91a3ef2489434015a2e826d6cb5ac0a64d30f724894340b07db72fd6cb5ac0951cc1d72189434040c80d1ad5cb5ac0ef1f0bd121894340a5ec3e11d5cb5ac06a91a3ef24894340
  bbox:
  - -107.1849479
  - 39.0713445
  - -107.1848796
  - 39.0714406
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000783 — Marble Jailhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text-only (photos not digitized); jailhouse. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized); Section 7 read where digitized, photo sheet viewed where digitized)

_____________________________________________________________________________ Narrative Description The Marble Jailhouse, 1901 The jailhouse is a small, frame, one-story, one-room, rectangular building with a front-gabled roof. The building is covered with wood drop siding with vertical planks at the gable ends. Another small, rectangular portion of the siding has been removed just east of the door, and is believed to have accommodated an electric light, which was removed at an unknown date. Above the window in the gabled end is a small hatch of vertical planks with metal hinges and a small wood swivel latch to keep it closed. North-facing side The north-facing side (rear) of the jailhouse features drop siding and vertical planks in the gable ends, with no windows or doors. Within the gable peak are two iron posts that would have accommodated direct current (DC) electricity.

## Match decision

Chosen GERS `33fe13f4-f125-4469-b197-b22a989084dd` v1, score 51.6, dist 13.4 m,
area 61 m², sources OpenStreetMap. score 51.6 dist 13.4m area 61m2 margin 17.2.
Anchor = footprint ring vertex-mean (-107.18491374999999, 39.071392525), never the NRHP point [-107.18502628899995, 39.07124119700006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.5×5.7 m block on footprint axes
   (u at 89.0°, front at +v), gable roof per nomination/photo.
2. Openings/features: 3 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, chimney; jailhouse.

Heights eave 3.6 m / total 5.5 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.6, 0.55, 0.48, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 16000783 Marble Jailhouse

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3.5/2.5/2/2/4 = 2.80 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: frame drop-siding jailhouse given stone palette, spurious chimney and invented rear openings
footprintProblem: none
