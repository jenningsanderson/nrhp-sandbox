---
nrhp_ref: 83001319
name: First Presbyterian Church
state: colorado
county: fremont
city: Canon City
address: Macon and 7th Sts.
gers_id: a95cde2c-ace6-40eb-8378-12681dd9b888
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.2387137
lat: 38.4429711
eave_height_m: 3.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001319
sculpt: sculpt.py
anchor:
  lon: -105.2387137
  lat: 38.4429711
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ff09890f474f5ac04de9aa8aba384340c89f03264b4f5ac073897ec8b6384340b8431e1c474f5ac06ca92803ac384340f0ada305434f5ac0470955c5af384340ff09890f474f5ac04de9aa8aba384340
  bbox:
  - -105.2389617
  - 38.4427494
  - -105.2384657
  - 38.4431928
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 1.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001319 — First Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; church steeple tower, rose window. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Constructed in 1900-1902, the church is of rough cut coursed reddish and buff stone. with an arched stained glass window on the east transcept wall. The dominant feature of the building is the over-sized tower on the southwest corner of the church. The base, which contains the formal entrance to the building, is in stone; the upper half of which is shingled and has arched louvered openings. The tower is capped by a classical entablature and topped by a fancdfully detailed spire. The stone entrance on the south side of the tower is pedimented, as is the identical opening on the west side that contains a three-light window instead of an entrance.

## Match decision

Chosen GERS `a95cde2c-ace6-40eb-8378-12681dd9b888` v2, score 61.4, dist 3.6 m,
area 1068 m², sources OpenStreetMap, Microsoft ML Buildings. score 61.4 dist 3.6m area 1068m2 margin 46.8.
Anchor = footprint ring vertex-mean (-105.2387137, 38.4429711), never the NRHP point [-105.23888921699995, 38.442918235000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.4×25.2 m block on footprint axes
   (u at 120.6°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 9 front bays × 1 stories, gothic openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; church steeple tower, rose window.

Heights eave 3.6 m / total 12.2 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.55, 0.5, 0.44, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 83001319 First Presbyterian Church

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2.5/1.5/3.5/2.5 = 2.40 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: oversized corner tower/spire and rose window reduced to token spire under huge roof on oversize footprint
footprintProblem: too-big
