---
nrhp_ref: 73000465
name: Grace Episcopal Church
state: colorado
county: clear-creek
city: Georgetown
address: Taos St., between 4th and 5th Sts.
gers_id: 742c4a2c-ef95-4f7a-b1d2-d59b57acd309
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.69637374999999
lat: 39.70512905
eave_height_m: 3.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000465.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000465.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000465
sculpt: sculpt.py
anchor:
  lon: -105.69637374999999
  lat: 39.70512905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004bf03ca78f6c5ac0f0822d1b42da43401a321ea5926c5ac07e09cb8e43da434032152c1f936c5ac0b5b2333b41da434063d34a21906c5ac0272c96c73fda43404bf03ca78f6c5ac0f0822d1b42da4340
  bbox:
  - -105.6964796
  - 39.7050714
  - -105.6962679
  - 39.7051867
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000465 — Grace Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; weak/assumptive match identity; steep gothic church, cross. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The original structure was built with the bell tower on top, however wind and weather caused the tower to collapse and the structure was rebuilt with the bell tower as a separate structure on the northeast corner on the building. The portal has its own gable roof covering the double door with its lancet fanlight. It has a gable roof and is marked by a plain door on the north side and a window in the rear (east). The base of the tower is plain board laid diagonally/ The open tapered tower is supported, by four corner posts and crossed diagonal braces on each side topped by a cross bar. The inscribed bell hanging from the top of the tower is still rung on Sunday mornings vrith the rope from below. The pinnacle roof is only slightly above the base of the gable roof of the church.

## Match decision

Chosen GERS `742c4a2c-ef95-4f7a-b1d2-d59b57acd309` v3, score 28.1, dist 11.9 m,
area 136 m², sources OpenStreetMap, Microsoft ML Buildings. REJECT merged 1631m2 top candidate (shared with Alpine Hose); chosen 136m2 footprint fits small steep-gable church in photo vs 291m2 neighbour.
Anchor = footprint ring vertex-mean (-105.69637374999999, 39.70512905), never the NRHP point [-105.69659610199994, 39.70518524500005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.4×8.2 m block on footprint axes
   (u at 162.6°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 5 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; steep gothic church, cross.

Heights eave 3.6 m / total 7.8 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.9, 0.88, 0.82, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 73000465 Grace Episcopal Church

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/2.5/2/4/3.5 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: steep Gothic front, gabled portal and separate open bell tower missing; token cross only
footprintProblem: none
