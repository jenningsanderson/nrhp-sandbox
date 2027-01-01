---
nrhp_ref: 96000355
name: Haxby House
state: colorado
county: gunnison
city: Marble
address: 101 W. Silver
gers_id: 9b78773f-eacf-4ae1-a2a4-0b2653379021
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.18839015
lat: 39.072835275
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000355.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000355.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000355
sculpt: sculpt.py
anchor:
  lon: -107.18839015
  lat: 39.072835275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b27966930dcc5ac0a593b60254894340da931ba00fcc5ac09a5bc6f2538943400a18b8970fcc5ac0e8ead85251894340e1fd028b0dcc5ac05f63f26151894340b27966930dcc5ac0a593b60254894340
  bbox:
  - -107.1884537
  - 39.0727943
  - -107.1883266
  - 39.0728763
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 2.0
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

# 96000355 — Haxby House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; house porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The Haxby House is a one-and-a-half story, wood frame, simplified Queen Anne residence located on the corner of Silver and First streets in Marble. The front gable roof with its overhanging rake and eaves is covered with a metal roof. The house has a stone foundation, clapboard siding with corner boards, and decorative shingles in the gable ends. The clapboard is painted yellow; the trim is painted brown; and the fishscale and diamond shingles in the gable ends are painted various shades of darker yellow. The house faces south and wooden steps and a wooden platform lead to the offset front entrance that is covered with a gable roof supported by turned posts. Adjacent to the porch is a large window and there are two, tall narrow windows on the upper level.

## Match decision

Chosen GERS `9b78773f-eacf-4ae1-a2a4-0b2653379021` v2, score 33.8, dist 6.2 m,
area 96 m², sources OpenStreetMap, Microsoft ML Buildings. score 33.8 dist 6.2m area 96m2 margin 33.8.
Anchor = footprint ring vertex-mean (-107.18839015, 39.072835275), never the NRHP point [-107.18845415399994, 39.072738548000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.8×8.9 m block on footprint axes
   (u at 1.1°, front at +v), gable roof per nomination/photo.
2. Openings/features: 3 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; house porch.

Heights eave 6.8 m / total 9.8 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.88, 0.85, 0.78, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 96000355 Haxby House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2/2/4 = 2.80 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: one-and-half-story yellow clapboard house with offset gabled porch rendered as pale two-story block without porch
footprintProblem: none
