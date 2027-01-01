---
nrhp_ref: 1049365
name: Vienna Bakery--Johnson Restaurant
state: colorado
county: gunnison
city: Gunnison
address: 122-124 N. Main St.
gers_id: 02514f37-74f6-4c28-9def-6a0e40e61dbe
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.926664125
lat: 38.54487565
eave_height_m: 6.8
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001425.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001425.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001425
sculpt: sculpt.py
anchor:
  lon: -106.926664125
  lat: 38.54487565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d316d7f84cbb5ac0aac596d4bf454340901bd9f04fbb5ac08046e9d2bf4543406cb823f74fbb5ac0a5564e31bd45434091555bfb4cbb5ac034e32318bd454340d316d7f84cbb5ac0aac596d4bf454340
  bbox:
  - -106.9267557
  - 38.5448332
  - -106.926573
  - 38.5449167
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 2.0
  - 2.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001425 — Vienna Bakery--Johnson Restaurant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; false front, porch awning on posts. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The Vienna Bakery is a two-story rectangular, late nineteenth century false front commercial building with a bracketed cornice. The entrance is slightly inset with a paneled and glazed door consisting of two arched vertical lights. Across the top of the false front is a flat wood cornice, with six sculpted brackets, added to the building in the early twentieth century. The small section of the wall that is visible near the front of the building is covered with stucco. However, the wall of the adjacent building is not as tall as the Bakery building and near the roof several feet of original board and batten siding is visible. This single-story addition has brick walls and a metal-clad shed roof.

## Match decision

Chosen GERS `02514f37-74f6-4c28-9def-6a0e40e61dbe` v1, score 90.0, dist 0.0 m,
area 144 m², sources OpenStreetMap. score 90.0 dist 0.0m area 144m2 margin 52.9.
Anchor = footprint ring vertex-mean (-106.926664125, 38.54487565), never the NRHP point [-106.92668816699995, 38.54489005900007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.2×15.7 m block on footprint axes
   (u at 89.7°, front at +v), flat roof per nomination/photo.
2. Openings/features: 2 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; false front, porch awning on posts.

Heights eave 6.8 m / total 7.5 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.45, 0.26, 0.2, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 04001425 Vienna Bakery--Johnson Restaurant

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2.5/2/2.5/4.5 = 2.70 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: false front with bracketed cornice and post-supported awning rendered with sloped roof and arched windows
footprintProblem: none
