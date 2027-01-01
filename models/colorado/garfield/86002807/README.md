---
nrhp_ref: 86002807
name: Taylor, Edward T., House
state: colorado
county: garfield
city: Glenwood Springs
address: 903 Bennett Ave.
gers_id: 6972ead8-38de-4ca1-bb45-cfc9afc3a6a1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.32200900000001
lat: 39.545112
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002807.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002807.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002807
sculpt: sculpt.py
anchor:
  lon: -107.32200900000001
  lat: 39.545112
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005e6743fe99d45ac064cc5d4bc8c54340e59a02999dd45ac064cc5d4bc8c54340e59a02999dd45ac0d7db662ac4c543405e6743fe99d45ac0d7db662ac4c543405e6743fe99d45ac064cc5d4bc8c54340
  bbox:
  - -107.322119
  - 39.545049
  - -107.321899
  - 39.545175
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 1.5
  - 2.5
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

# 86002807 — Taylor, Edward T., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; full porch with pediment. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The rectangular frame block is capped by a deeply overhanging hipped roof, supported by brackets. A large dormer is set into each of the four gables. The building rests on a rusticated stone foundation, interrupted on the front by frame grills. Among the major stylistic features of the facade is a prominent one-story Colonial Revival porch with denticulated cornice and a central projecting gable. The porch, supported by ..Doric columns, extends: across the full length of the front (east) elevation. Steps lead up to the porch from the east side as well as from the front of the house.

## Match decision

Chosen GERS `6972ead8-38de-4ca1-bb45-cfc9afc3a6a1` v2, score 31.5, dist 8.5 m,
area 265 m², sources OpenStreetMap, Microsoft ML Buildings. score 31.5 dist 8.5m area 265m2 margin 17.5.
Anchor = footprint ring vertex-mean (-107.32200900000001, 39.545112), never the NRHP point [-107.32180038499996, 39.54518277600005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.9×13.9 m block on footprint axes
   (u at 0.0°, front at +v), hip roof per nomination/photo.
2. Openings/features: 5 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney, dormers; full porch with pediment.

Heights eave 6.8 m / total 11.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.4, 0.3, 0.24, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 86002807 Taylor, Edward T., House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3.5/3/1.5/2.5/4 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: full-length Doric porch with central pediment and roof dormers absent
footprintProblem: none
