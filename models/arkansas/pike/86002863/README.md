---
nrhp_ref: '86002863'
name: Pike County Courthouse
state: arkansas
county: pike
city: Murfreesboro
address: Courthouse Sq.
gers_id: 6f7524c8-84e9-48be-9c9b-7549bbeb5d0e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.69003880833333
lat: 34.06219553333333
eave_height_m: 10.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002863.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002863.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002863
sculpt: sculpt.py
anchor:
  lon: -93.69003880833333
  lat: 34.06219553333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000002cd7db662a6c57c0f82ddf9ff707414031bf89d72b6c57c09f2a95a6f7074140ae3c92dc2b6c57c0fac385f2f407414014083bc52a6c57c07d467dedf4074140fcc56cc92a6c57c0e3738291f2074140d3669c86286c57c0bff9c385f2074140eba86a82286c57c018dd30c0f4074140456a357f276c57c09b5f28bbf4074140c8ec2c7a276c57c0c94d1e60f7074140e5a37b8c286c57c0db8afd65f70741405c058c89286c57c07b4e7adff80741406d9857642a6c57c0e089b4e8f80741402cd7db662a6c57c0f82ddf9ff7074140
  bbox:
  - -93.6901771
  - 34.0620887
  - -93.6899095
  - 34.0622836
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002863 — Pike County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

1931-32 three-story Art Deco Pike County Courthouse, brick/limestone, cross plan wings projecting at four angles, north full-height entrance projection limestone frontispiece double windows/doors, limestone band Greek key/shield between first/second floors, corner pilasters limestone caps, windows between pilasters each story (orig 6/6, replaced 1/1), east/west two bays, rear side bays two windows/story, south four bays, square inner SE/SW towers limestone caps, limestone parapet roof rising to point over entrance inverted palmette. Section 7 read, photos viewed (Photos PDF placeholder).

## Match decision

Chosen GERS `6f7524c8-84e9-48be-9c9b-7549bbeb5d0e` v4, score 90.0, dist 0.0 m,
area 369.4 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, dist 0.0m, area 369.4m2, margin 65; cross-plan outline with north projection. Identity confident.
Anchor = footprint ring vertex-mean (-93.69003880833333, 34.06219553333333), never the NRHP point
(-93.69001304699998, 34.06214965600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0°, v=u+90°), roof/tower massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/awnings/porch/chimneys/dormers/signage discs as documented; lettering not modelled (Stage 3).

Heights eave 10.2 m / total 11.4 m from nomination form and photo proportion.
Palette wall [0.72, 0.64, 0.52, 1], roof [0.45, 0.42, 0.38, 1], accent [0.85, 0.82, 0.74, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos in Text PDF were sufficient (Photos PDF is a placeholder image, not digitized photos).

## Judge reviews

# Judge — 86002863 Pike County Courthouse (arkansas/pike)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: stepped limestone parapet rising to a point with inverted palmette over the north entrance is missing; roof reads as flat inset tray
footprintProblem: none

Three-storey Art Deco cross-plan mass, north entrance projection with steps, limestone band, corner pilasters and regular windows between pilasters match photos and point-in footprint. But the defining stepped parapet silhouette, Greek-key/shield band and square inner towers with limestone caps are weak, and brick/limestone palette is washed tan (wall texture not shown by renderer; palette judged from spec).

Regression/detail: window bays regular on all elevations (good); silhouette detail fails at parapet/palmette; no dormers/chimneys invented.
