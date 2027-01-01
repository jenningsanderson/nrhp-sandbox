---
nrhp_ref: 86001123
name: Winegar Building
state: colorado
county: kit-carson
city: Burlington
address: 494--498 Fourteenth St.
gers_id: 174c8e98-d239-468e-8d98-d7ed62962447
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.26767219999999
lat: 39.3056378
eave_height_m: 7.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001123
sculpt: sculpt.py
anchor:
  lon: -102.26767219999999
  lat: 39.3056378
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c00303081f9159c0569bff571da74340c00303081f9159c0a759a0dd21a743401d226e4e259159c0d7dd3cd521a743401d226e4e259159c0861f9c4f1da74340c00303081f9159c0569bff571da74340
  bbox:
  - -102.267902
  - 39.305582
  - -102.267519
  - 39.305721
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001123 — Winegar Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized))

Classical Revival 2-story light brick commercial, classical cornice pilasters Ionic capitals, central parapet pediment, stone belt course, flat-head double-hung windows stone lintels/keystones, 1920 1-story portico balustrade+enclosed porch. Photos not digitized (PNG placeholder).

## Match decision

Chosen GERS `174c8e98-d239-468e-8d98-d7ed62962447` v4, candidate #0, score 35.9, dist 4.1 m,
area 506.4 m², name None, sources ['Microsoft ML Buildings'], evidence ['dist 4.1m'].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-102.26767219999999, 39.3056378), never the NRHP point [-102.26789947399999, 39.30575677500008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.1×15.3 m block on footprint axes (u at 0.2°,
   front at +v), flat roof, eave 7.8 m / total 8.8 m.
2. Openings/features: 6 front bays, 2 floor(s), rect windows, central door;
   features: portico,balcony.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.78, 0.62, 0.45, 1] roof [0.45, 0.42, 0.4, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 86001123 Winegar Building

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text-only (photos not digitized); candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3.5, features 2.5, materials/color 3.5, footprint fit 3.5 (mean 3.30)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: central parapet pediment, Ionic pilasters/cornice and 1920 portico/balustrade not legible; regular 2-story flat block only
footprintProblem: none
