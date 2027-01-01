---
nrhp_ref: 84000878
name: Sciumbato, Daniel, Grocery Store
state: colorado
county: otero
city: La Junta
address: 706 2nd St.
gers_id: 012efd83-a7c9-49be-8d6a-e2a26acb11e6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.55337499999999
lat: 37.986252300000004
eave_height_m: 7.7
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000878.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000878.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000878
sculpt: sculpt.py
anchor:
  lon: -103.55337499999999
  lat: 37.986252300000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001658b6c56be359c0032269dc40fe42401c469ca96be359c05f854a123afe42402f5e3d3869e359c0d0f8742b3afe42402970575469e359c0749593f540fe42401658b6c56be359c0032269dc40fe4240
  bbox:
  - -103.5534529
  - 37.9861472
  - -103.5532971
  - 37.9863574
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 1.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000878 — Sciumbato, Daniel, Grocery Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; weak/assumptive match identity; false-front store + pyramidal house. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Name historic Daniel\Sc±umbato/Grocery Store and or common Daniel Sciumbato Grocery Store 2. Houses in the area vary from small "shotgun" dwellings to larger two-story structures. The Sciumbato Grocery is composed of two distinct parts: A one-story frame grocery of c. 1908 construction and, attached to the rear (south), a two-story brick residence built for the owner c. Located on the property when it was purchased by Daniel Sciumbato in 1901 was a tworoom adobe house, A frame commercial structure was constructed in front of the adobe c. A single wood storefront lintel extends across the bays.

## Match decision

Chosen GERS `012efd83-a7c9-49be-8d6a-e2a26acb11e6` v2, score 12.7, dist 27.3 m,
area 301 m², sources OpenStreetMap, Microsoft ML Buildings. score 12.7 dist 27.3m area 301m2 margin 12.7; WEAK/assumptive match (nearest by far, next candidate 273.5m) flagged held-identity.
Anchor = footprint ring vertex-mean (-103.55337499999999, 37.986252300000004), never the NRHP point [-103.55329812099995, 37.98660356600004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.9×13.1 m block on footprint axes
   (u at 91.5°, front at +v), pyramidal roof per nomination/photo.
2. Openings/features: 7 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; false-front store + pyramidal house.

Heights eave 7.7 m / total 13.2 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette frame/brick walls [0.6, 0.45, 0.32, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 84000878 Sciumbato, Daniel, Grocery Store

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2.5/1.5/3/2.5 = 2.30 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: one-story false-front store plus rear two-story house collapsed into single pyramidal block; weak identity
footprintProblem: unsure-match
