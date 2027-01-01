---
nrhp_ref: 92001847
name: Hammar, Benjamin, House
state: colorado
county: douglas
city: Castle Rock
address: 203 Cantril St.
gers_id: 3914bffd-c076-48c0-babd-066c31bb464c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.85648796666668
lat: 39.371583316666666
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001847.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001847.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001847
sculpt: sculpt.py
anchor:
  lon: -104.85648796666668
  lat: 39.371583316666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b9c89816d0365ac0bc60cb8690af4340bfe4901ed0365ac0927fc1c991af43401195fc3ed2365ac07a0fe1a991af434000411427d2365ac070fd05cc8daf4340605221c3cf365ac0db6b41ef8daf43406c8a11d3cf365ac0a41efd8a90af4340b9c89816d0365ac0bc60cb8690af4340
  bbox:
  - -104.8565824
  - 39.3715148
  - -104.8564308
  - 39.3716366
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001847 — Hammar, Benjamin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; stone house, balcony porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

1887 of native Douglas County Rhyolite stone, the house follows a an irregular plan. The rectangular stone section has a high-pitched side gable roof with a small front gable on the center of the principal south facade. On the second story in the center of the front gable is a glazed and paneled wooden door which opens onto a wooden porch with a balustrade of square posts and railings. The porch, which has a frieze of flat, cut-out boards, covers the main entrance to the house, a recessed panel door with one light and a transom. A photograph and a drawing indicate that the porch was installed after 1889 and before 1900. The windows of the symmetrically arranged three bay south facade are four over four double hung wood sash with heavy, dressed stone sills.

## Match decision

Chosen GERS `3914bffd-c076-48c0-babd-066c31bb464c` v2, score 90.0, dist 0.0 m,
area 159 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 dist 0.0m area 159m2 margin 61.9.
Anchor = footprint ring vertex-mean (-104.85648796666668, 39.371583316666666), never the NRHP point [-104.85658155199997, 39.37162705600008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.4×12.9 m block on footprint axes
   (u at 2.2°, front at +v), gable roof per nomination/photo.
2. Openings/features: 3 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; stone house, balcony porch.

Heights eave 6.8 m / total 11.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.62, 0.52, 0.42, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 92001847 Hammar, Benjamin, House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2/3.5/4.5 = 3.10 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: center front gable and balcony porch missing; rectangular sash rendered arched
footprintProblem: none
