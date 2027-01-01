---
nrhp_ref: 84000877
name: Finney, Dr. Frank, House
state: colorado
county: otero
city: La Junta
address: 608 Belleview Ave.
gers_id: 9d9d8187-2458-4dc8-b56b-85644fb41330
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.54743566666667
lat: 37.98227408333333
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000877.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000877.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000877
sculpt: sculpt.py
anchor:
  lon: -103.54743566666667
  lat: 37.98227408333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000066a8c310be359c08f96b9afb9fd4240df6fb4e306e359c0e2c226d7b9fd4240d96ac5ed06e359c04c6da983bcfd424084a8b17309e359c005792c6cbcfd42409cea7f6f09e359c0f4cbbb45bbfd424018a76b370be359c053d4f434bbfd4240066a8c310be359c08f96b9afb9fd4240
  bbox:
  - -103.5475596
  - 37.9822292
  - -103.5472955
  - 37.9823155
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 1.5
  - 3.0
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

# 84000877 — Finney, Dr. Frank, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; corner tower, two-story portico. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The 2^ story brick Edwardian vernacular building was constructed in 1899 with elaborate Colonial Revival detailing. The house, asymmetrical with a side? gable roof, has as the most dominant features a two-story portico extending across the front facade, and a corner tower at the north end of the front wall. In addition to the classical elements, other trim that adds to the richness of the exterior include stone sills and lintels for most of the bays. On the south, the upper half of the two-story wrap-around porch has been enclosed. Just west of the porch is a round arched window with stained glass in the lunette and stone arch with keystone. The remaining windows on the wall are square with stone lintels and sills.

## Match decision

Chosen GERS `9d9d8187-2458-4dc8-b56b-85644fb41330` v4, score 37.2, dist 2.8 m,
area 172 m², sources Microsoft ML Buildings. score 37.2 dist 2.8m area 172m2 margin 7.6.
Anchor = footprint ring vertex-mean (-103.54743566666667, 37.98227408333333), never the NRHP point [-103.54734710199995, 37.98233946700003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.0×8.2 m block on footprint axes
   (u at 1.3°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 6 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; corner tower, two-story portico.

Heights eave 6.8 m / total 11.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.5, 0.26, 0.2, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 84000877 Finney, Dr. Frank, House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/1.5/3/4 = 2.80 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: dominant corner tower and two-story front portico absent; roof form mangled
footprintProblem: none
