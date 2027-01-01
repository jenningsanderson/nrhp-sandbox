---
nrhp_ref: 98000293
name: Edgerton House
state: colorado
county: gunnison
city: Gunnison
address: 514 W. Gunnison Ave.
gers_id: 89ff2b4f-2578-4372-9b8d-4061326f82e6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.9331291
lat: 38.542616775
eave_height_m: 3.6
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000293
sculpt: sculpt.py
anchor:
  lon: -106.9331291
  lat: 38.542616775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008450943ab7bb5ac059f734cc75454340a7c17e99b9bb5ac0d6462bad754543408f68a78bb9bb5ac0ad8b3622734543406df7bc2cb7bb5ac0c5fb1642734543408450943ab7bb5ac059f734cc75454340
  bbox:
  - -106.9332031
  - 38.5425761
  - -106.9330551
  - 38.5426574
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 2.0
  - 2.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000293 — Edgerton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; small cabin house. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Its height of 43 feet makes it a highly visible feature. The Edgerton House property, shaded by several cottonwood trees, includes three contributing buildings on a parcel of land measuring 75 x 120 feet: a boarding house/hotel, a lunch counter/cafe, and a privy. Boarding House/Hotel This two story building, with an attic, is in fair condition and has a rectangular floor plan measuring 73 x 29 feet. In 1989, the side gabled roof was covered with red corrugated aluminum that replaced asphalt shingles that were installed at an unknown date. Brick chimneys pierce the roof toward the north and south ends. On the east, there is an enclosed entry porch that was constructed sometime between 1899 and 1920.

## Match decision

Chosen GERS `89ff2b4f-2578-4372-9b8d-4061326f82e6` v4, score 30.7, dist 9.3 m,
area 109 m², sources Microsoft ML Buildings. score 30.7 dist 9.3m area 109m2 margin 8.5.
Anchor = footprint ring vertex-mean (-106.9331291, 38.542616775), never the NRHP point [-106.93330351599997, 38.54255521700003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.6×8.6 m block on footprint axes
   (u at 1.9°, front at +v), gable roof per nomination/photo.
2. Openings/features: 3 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney; small cabin house.

Heights eave 3.6 m / total 6.5 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.55, 0.45, 0.35, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 98000293 Edgerton House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2.5/2/2/2.5 = 2.20 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: two-story 73x29ft boarding house with red side-gable roof modelled as one-story cabin on half-size footprint
footprintProblem: too-small
