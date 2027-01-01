---
nrhp_ref: 66000243
name: Georgetown Schoolhouse
state: colorado
county: clear-creek
city: Georgetown-Silver Plume
address: I-70
gers_id: c47824a0-29b3-4093-8523-0691ff88573b
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.695918525
lat: 39.7076649
eave_height_m: 6.8
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000243.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000243.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000243
sculpt: sculpt.py
anchor:
  lon: -105.695918525
  lat: 39.7076649
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008580d7c2876c5ac02a183a1b97da43400c6f7b278b6c5ac0be75b46098da43407df612198c6c5ac0c7eea76b92da43402ba803b4886c5ac033912d2691da43408580d7c2876c5ac02a183a1b97da4340
  bbox:
  - -105.6960509
  - 39.7075546
  - -105.6957862
  - 39.7077752
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000243 — Georgetown Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; schoolhouse cupola. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Hammil House and Offices (Photos #1 and #2) is a two and one-half story clapboard structure on a stone foundation. There is a steep gabled, wood shingle roof which is dotted intermittenly with dormers and brick chimneys. The house has front concrete windows and is divided by simple wood tracery into twin arches. Improvements to the house include construction of the center and back wings, the glass solarium, and the addition of matching sets of oriel and bay windows on the north and south facades. The South Building is fashioned of stone blocks in Flemish bond. The building, two-stories high, has a hipped roof with deck and iron railings.

## Match decision

Chosen GERS `c47824a0-29b3-4093-8523-0691ff88573b` v3, score 120.0, dist 0.0 m,
area 380 m², sources OpenStreetMap, Microsoft ML Buildings. score 120.0 dist 0.0m area 380m2 margin 61.3.
Anchor = footprint ring vertex-mean (-105.695918525, 39.7076649), never the NRHP point [-105.69599127899994, 39.70763202300003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.7×18.3 m block on footprint axes
   (u at 76.2°, front at +v), hip roof, tower per nomination/photo.
2. Openings/features: 6 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney, dormers; schoolhouse cupola.

Heights eave 6.8 m / total 12.3 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone/brick walls [0.62, 0.5, 0.4, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 66000243 Georgetown Schoolhouse

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2.5/3/4.5 = 3.20 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: cupola is token pyramid and arched openings generic; README evidence does not describe schoolhouse clearly
footprintProblem: none
