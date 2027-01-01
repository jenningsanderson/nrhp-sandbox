---
nrhp_ref: 84000022
name: Robison Mansion
state: colorado
county: fremont
city: Canon City
address: 12 Riverside Dr.
gers_id: 874bdf3d-dabd-4cd1-99de-285b0c3e54a0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.244838775
lat: 38.43397405
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000022
sculpt: sculpt.py
anchor:
  lon: -105.244838775
  lat: 38.43397405
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000977329aeaa4f5ac0e1421ec18d374340d1579066ac4f5ac01d75745c8d374340c6f18d32ac4f5ac02acd412b8b374340c1adbb79aa4f5ac0ee9aeb8f8b374340977329aeaa4f5ac0e1421ec18d374340
  bbox:
  - -105.2448975
  - 38.4339346
  - -105.24478
  - 38.4340135
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000022 — Robison Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; mansion porch, dormers. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The two-story carriage house, now converted into a restaurant, is at the far south end of the lot along Douglas Avenue. The house, constructed in 1884, is three stories with an irregular plan, a mansard roof and a symmetrical front facade facing north. Perhaps most distinctive is the front portico, added in 1890, extending almost the width of the first story. Each has a low mansard roof supported by columns with unadorned capitals with bracketed eaves. The tall, narrow doors and windows on the first and second stories of the front facade are double. The mansard roof exhibits a deep cornice with bracketing which is broken in the center by a gambrel roofed extension of the front wall.

## Match decision

Chosen GERS `874bdf3d-dabd-4cd1-99de-285b0c3e54a0` v4, score 69.4, dist 0.6 m,
area 70 m², sources Microsoft ML Buildings. score 69.4 dist 0.6m area 70m2 margin 5.9.
Anchor = footprint ring vertex-mean (-105.244838775, 38.43397405), never the NRHP point [-105.2448325658788, 38.43401432202452].

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.3×7.5 m block on footprint axes
   (u at 8.2°, front at +v), mansard roof, tower per nomination/photo.
2. Openings/features: 2 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, dormers; mansion porch, dormers.

Heights eave 6.8 m / total 11.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.6, 0.48, 0.38, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 84000022 Robison Mansion

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/2.5/2/3/2.5 = 2.50 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: three-story mansard mansion with full portico modelled on 70m2 footprint, portico/dormers barely read
footprintProblem: too-small
