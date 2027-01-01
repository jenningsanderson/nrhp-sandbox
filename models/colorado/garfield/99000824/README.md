---
nrhp_ref: 99000824
name: Citizens National Bank Building
state: colorado
county: garfield
city: Glenwood Springs
address: 801 Grand Ave.
gers_id: 25c36608-0c14-4e32-8455-24d07af2871d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.325136
lat: 39.546533999999994
eave_height_m: 11.3
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000824.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000824.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000824
sculpt: sculpt.py
anchor:
  lon: -107.325136
  lat: 39.546533999999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007dbe1c2cd2d45ac04eb4ab90f2c54340d9d946f2cbd45ac06ccd565ef2c54340cda156e2cbd45ac09f724c16f7c5434071862c1cd2d45ac08159a148f7c543407dbe1c2cd2d45ac04eb4ab90f2c54340
  bbox:
  - -107.3253279
  - 39.546459
  - -107.3249441
  - 39.546609
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000824 — Citizens National Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; corner bank block, cornice. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Oriented lengthwise on an east to west axis with the main entrance facing to the east and a secondary entrance along the north elevation, the three-story 15,000-square-foot building is prominently located on the southwest corner of Grand Ave. Three stories tall, it is one of the most prominent buildings in downtown Glenwood Springs (all but a few of the downtown commercial buildings are one or two stories in height). However, it also exhibits strong secondary elements of the 20th Century Commercial Style in the form of its size (which is large within the context of its surroundings), flat roof and projecting cornice, Chicago-style windows on the upper floors, and its history of use as an office building. Rising from a heavy concrete foundation, the tan brick walls of the Citizens National Bank Building are laid in stretcher bond coursing, with granite base plates and richly-applied terra cotta and brick ornamentation highlighting the primary north and east elevations. The roof is flat and finished on the east and north elevations with a brick parapet wall. One brick chimney, heavily 

## Match decision

Chosen GERS `25c36608-0c14-4e32-8455-24d07af2871d` v2, score 33.5, dist 6.5 m,
area 522 m², sources OpenStreetMap, Microsoft ML Buildings. score 33.5 dist 6.5m area 522m2 margin 16.4.
Anchor = footprint ring vertex-mean (-107.325136, 39.546533999999994), never the NRHP point [-107.32487035099996, 39.54651780700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.6×15.9 m block on footprint axes
   (u at 178.8°, front at +v), flat roof per nomination/photo.
2. Openings/features: 9 front bays × 3 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, chimney; corner bank block, cornice.

Heights eave 11.3 m / total 12.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick/stone walls [0.62, 0.5, 0.4, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 99000824 Citizens National Bank Building

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3.5/2.5/2/3/4 = 3.00 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: Chicago windows, ground-floor storefront, projecting cornice and parapet missing; openings undersized
footprintProblem: none
