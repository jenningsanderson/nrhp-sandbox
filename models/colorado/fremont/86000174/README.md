---
nrhp_ref: 86000174
name: US Post Office--Florence Main
state: colorado
county: fremont
city: Florence
address: 121 N. Pikes Peak St.
gers_id: 6826efcc-b5e9-4d5c-b8eb-3cd043881739
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.11791943333333
lat: 38.39078283333333
eave_height_m: 3.6
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000174
sculpt: sculpt.py
anchor:
  lon: -105.11791943333333
  lat: 38.39078283333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004cdccfce8e475ac01cdf28c3023243403079a8128a475ac00b04a67801324340ae275f7589475ac0ebbead050732434042823d818b475ac0c1f74894073243401848abb58b475ac0d9e32abb053243409f50f4658e475ac015861277063243404cdccfce8e475ac01cdf28c302324340
  bbox:
  - -105.1180913
  - 38.3906699
  - -105.1177648
  - 38.3908563
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.5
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

# 86000174 — US Post Office--Florence Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; post office parapet. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The original site survey (11-23-35) indicates that there were a single-story frame house and a brick commercial building on the subject property. The single-story structure is constructed of hollow tile faced with tan brick. It has a concrete front entrance and concrete foundation. The windows are rectangular, recessed, and NA OMB No. The fluted concrete facing surrounding the front door and two adjacent windows is of note. There is also a cast rectangular panel with a zigzag modern design over the front door.

## Match decision

Chosen GERS `6826efcc-b5e9-4d5c-b8eb-3cd043881739` v4, score 33.4, dist 6.6 m,
area 396 m², sources Microsoft ML Buildings. score 33.4 dist 6.6m area 396m2 margin 30.3.
Anchor = footprint ring vertex-mean (-105.11791943333333, 38.39078283333333), never the NRHP point [-105.11814101999994, 38.39083149700008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.1×17.1 m block on footprint axes
   (u at 170.2°, front at +v), flat roof per nomination/photo.
2. Openings/features: 7 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; post office parapet.

Heights eave 3.6 m / total 4.3 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.78, 0.68, 0.54, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 86000174 US Post Office--Florence Main

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/3.5/3.5 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: flat-roof tan brick post office rendered with dark pyramidal roof; fluted entrance surround/panel missing
footprintProblem: none
