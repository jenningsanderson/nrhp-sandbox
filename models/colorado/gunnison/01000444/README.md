---
nrhp_ref: 262436
name: Crested Butte Denver and Rio Grande Railroad Depot
state: colorado
county: gunnison
city: Crested Butte
address: 716 Elk Ave.
gers_id: ad055cfe-afed-42d8-95f2-1135e21312cb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.97856158125
lat: 38.86945533125
eave_height_m: 4.1
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000444.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000444.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000444
sculpt: sculpt.py
anchor:
  lon: -106.97856158125
  lat: 38.86945533125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000003d6766c19fbe5ac0ef377fb8506f4340a7cccd37a2be5ac06cb587bd506f4340306bbd3aa2be5ac09de96f534d6f4340b3637ec9a1be5ac0082a99524d6f43405a6034d0a1be5ac02abd80a8456f43408a743fa7a0be5ac06b7efca5456f434060f591a5a0be5ac06aa6d656476f4340c0e95dbc9fbe5ac0ac675254476f4340966ab0ba9fbe5ac04c87f315496f434001d64fa4a0be5ac00ac67718496f43403776e4a3a0be5ac02eca6c90496f4340787c7bd7a0be5ac0c3894391496f4340e3bca4d6a0be5ac05d34643c4a6f4340c0b8af5ea0be5ac0c8748d3b4a6f4340c0b8af5ea0be5ac015ca1d914a6f43408544dac69fbe5ac0810a47904a6f43403d6766c19fbe5ac0ef377fb8506f4340
  bbox:
  - -106.9786517
  - 38.869313
  - -106.9784991
  - 38.8696515
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 1.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000444 — Crested Butte Denver and Rio Grande Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; depot, cross gable, wide eaves. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

There is a central red brick chimney with a corbelled cap, and the roof has wood shingle roofing. At the apex of each of the four gable faces is a pediment ornamented with a sunburst motif decoration in the tympanum; there are louvered vents on the north and south gables. Paired two-over-two-light double-hung sash windows are placed immediately beneath the thick horizontal molding at the base of the sunburst on the north, east, and west gables, while two small, two-light windows are on the south gable. The north gable face beneath the molding is ornamented with fishscale shingles, while the east, west, and south faces have coursed square shingles. The gable face flares outward above the first story on the north gable end, and a course of molding divides the upper and lower stories. The first story has horizontal siding on the upper walls to sill level, and vertical board siding on the lower walls from sill level to the foundation.

## Match decision

Chosen GERS `ad055cfe-afed-42d8-95f2-1135e21312cb` v2, score 34.1, dist 5.9 m,
area 381 m², sources OpenStreetMap, Microsoft ML Buildings. score 34.1 dist 5.9m area 381m2 margin 18.8.
Anchor = footprint ring vertex-mean (-106.97856158125, 38.86945533125), never the NRHP point [-106.97867125399995, 38.86970181800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.8×11.6 m block on footprint axes
   (u at 90.0°, front at +v), gable roof per nomination/photo.
2. Openings/features: 9 front bays × 1 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, chimney; depot, cross gable, wide eaves.

Heights eave 4.1 m / total 8.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.85, 0.8, 0.7, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 01000444 Crested Butte Denver and Rio Grande Railroad Depot

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2.5/1.5/3/3 = 2.40 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: four sunburst-pediment cross gables and flared siding collapsed into long plain gable; footprint covers depot complex
footprintProblem: too-big
