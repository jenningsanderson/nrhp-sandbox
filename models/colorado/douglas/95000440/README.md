---
nrhp_ref: 95000440
name: First National Bank of Douglas County
state: colorado
county: douglas
city: Castle Rock
address: 300 Wilcox St.
gers_id: 1407af63-f26f-45a7-af9c-73745c1b7457
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.85968619090909
lat: 39.37255275454545
eave_height_m: 11.3
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000440.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000440.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000440
sculpt: sculpt.py
anchor:
  lon: -104.85968619090909
  lat: 39.37255275454545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000c6e2923e08375ac015037f53b3af43400ed70f5608375ac025c918c4acaf43403f2201fe04375ac04e1ab4a1acaf43403f2201fe04375ac0f4c87ac5aeaf4340f2e379ba04375ac0f4c87ac5aeaf4340632992af04375ac0299485afafaf434075f3435b04375ac0299485afafaf434075f3435b04375ac0db526232b0af43401605b0b703375ac0db526232b0af4340abf298dc03375ac01dcc26c0b0af4340f2b803d003375ac04b5ef81cb3af4340c6e2923e08375ac015037f53b3af4340
  bbox:
  - -104.8598838
  - 39.3724558
  - -104.8596019
  - 39.3726601
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000440 — First National Bank of Douglas County

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; bank block cornice, arched windows. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Constructed by the Bank in 1904, the foundation of this Late Victorian Two-Part Corner Commercial building is smooth rhyolite stone that has been capped with concrete. The rectangular building is one standard lot or twenty-five feet (25') across on the west side that faces Wilcox and sixty feet (60') on the south side that faces Third Street. The building is constructed of brick with west and south sides faced in rhyolite stone quarried at the Santa Fe Quarry west of Castle Rock, Colorado and the east and north sides are covered with stucco. On Wilcox Street, it has two single-pane, rectangular windows with two-pane transoms above them. A stringcourse of narrow stone divides the first and second stories on both sides. The second story was a meeting hall for several of the town's fraternal organizations.

## Match decision

Chosen GERS `1407af63-f26f-45a7-af9c-73745c1b7457` v1, score 90.0, dist 0.0 m,
area 456 m², sources OpenStreetMap. score 90.0 dist 0.0m area 456m2 margin 54.1.
Anchor = footprint ring vertex-mean (-104.85968619090909, 39.37255275454545), never the NRHP point [-104.85983021499999, 39.372622223000064].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.3×20.5 m block on footprint axes
   (u at 178.5°, front at +v), flat roof, tower per nomination/photo.
2. Openings/features: 6 front bays × 3 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch; bank block cornice, arched windows.

Heights eave 11.3 m / total 15.5 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone/brick walls [0.55, 0.38, 0.28, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 95000440 First National Bank of Douglas County

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2.5/2/3/2 = 2.30 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: 25x60ft two-story bank modelled three stories on square 456m2 footprint with pyramidal roof
footprintProblem: too-big
