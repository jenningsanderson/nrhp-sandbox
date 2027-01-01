---
nrhp_ref: 84000853
name: Fisher-Zugelder House and Smith Cottage
state: colorado
county: gunnison
city: Gunnison
address: 601 N. Wisconsin St.
gers_id: 9dc8e0d4-350b-4445-ab5a-7cb5cd9a42a8
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.92879666249999
lat: 38.5501085
eave_height_m: 6.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000853.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000853.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000853
sculpt: sculpt.py
anchor:
  lon: -106.92879666249999
  lat: 38.5501085
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c6ede1dc70bb5ac0c8e5e4ea6c4643400103f7f271bb5ac0f26492ec6c4643408aa1e6f571bb5ac0bed3090d69464340c01369d171bb5ac02a14330c69464340c01369d171bb5ac04d32cdcf684643401f1f3efa70bb5ac024b31fce684643401f1f3efa70bb5ac095545c0b69464340852c66df70bb5ac00095850a69464340c6ede1dc70bb5ac0c8e5e4ea6c464340
  bbox:
  - -106.9288306
  - 38.5500734
  - -106.9287636
  - 38.5501991
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000853 — Fisher-Zugelder House and Smith Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; stone house, porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

This massiveness is tempered by intricate stone carvings and wood embellishments. Originally on the site's north-west corner there stood a barn which was razed circa 1958.1 The most complex structure on the property is the Fisher-Zugelder House; it is a two story, gabled, sandstone, residential building. The house is comprised of two distinct parts, as if separate simple gabled structures were consolidated; there is, in fact, a common stone wall between the two sections. The main, two story portion is on an east/west axis and measures 23' X 25'; the less dominant, single story component is on a north/south axis, measures 15' X 25', and is off-set to the south, creating an irregular "L" plan. The single story part was divided into a kitchen and a study. It is a sandstone, single-storied,simple gabled structure on a north/south axis.

## Match decision

Chosen GERS `9dc8e0d4-350b-4445-ab5a-7cb5cd9a42a8` v1, score 29.7, dist 10.3 m,
area 80 m², sources OpenStreetMap. score 29.7 dist 10.3m area 80m2 margin 4.7.
Anchor = footprint ring vertex-mean (-106.92879666249999, 38.5501085), never the NRHP point [-106.92874037999997, 38.54998363300007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.8×5.8 m block on footprint axes
   (u at 89.8°, front at +v), gable roof per nomination/photo.
2. Openings/features: 4 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney, dormers; stone house, porch.

Heights eave 6.8 m / total 8.8 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.55, 0.48, 0.4, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 84000853 Fisher-Zugelder House and Smith Cottage

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/3.5/3 = 2.80 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: L-plan two-part stone house with porch and Smith Cottage collapsed into single two-story block
footprintProblem: one-of-several
