---
nrhp_ref: 70000155
name: Toll House
state: colorado
county: clear-creek
city: Georgetown
address: S side of Georgetown adjacent to I-70
gers_id: 6fde2d23-58f8-4b50-9319-3041b8210ac3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.703495875
lat: 39.7042031
eave_height_m: 3.6
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000155
sculpt: sculpt.py
anchor:
  lon: -105.703495875
  lat: 39.7042031
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d9870673056d5ac0282c4c3a25da434008a7aa75076d5ac08f119a6e23da4340bbc7e3b3066d5ac0bf11386d21da43405708abb1046d5ac0592cea3823da4340d9870673056d5ac0282c4c3a25da4340
  bbox:
  - -105.7035803
  - 39.7041451
  - -105.7034115
  - 39.7042611
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 1.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000155 — Toll House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; toll house porch, finial. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Pohle house is constructed upon a wood.^fra.me of 10" /x^/lO" beams and ty" x 4" uprights, to which is tied a brick veneer. The most architectural features of this style are the center front lancet wind with simple window tracery and drip molding, and the steep, pointed gable. The roof is a cross gable, with no trim except for a massiive pendant at the foremost apex of the center front gable, which originally extended into a finial. The lancet windowed door opens onto a porch-top balcony. The porch roof is supported by four octagonal columns, with two engaged columns attached to the facade. The porch?balustrade is also made up of flat wood cut-outs.

## Match decision

Chosen GERS `6fde2d23-58f8-4b50-9319-3041b8210ac3` v1, score 18.9, dist 21.1 m,
area 96 m², sources OpenStreetMap. score 18.9 dist 21.1m area 96m2 margin 18.9.
Anchor = footprint ring vertex-mean (-105.703495875, 39.7042031), never the NRHP point [-105.70358741299998, 39.70442226700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.2×7.8 m block on footprint axes
   (u at 30.0°, front at +v), gable roof per nomination/photo.
2. Openings/features: 3 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney; toll house porch, finial.

Heights eave 3.6 m / total 6.3 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.75, 0.68, 0.58, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 70000155 Toll House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/2/1.5/3/4 = 2.60 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: cross gable with lancet window, finial pendant and columned porch-balcony missing
footprintProblem: none
