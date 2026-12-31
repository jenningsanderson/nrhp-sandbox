---
nrhp_ref: '93000746'
name: First Presbyterian Church
state: arizona
county: maricopa
city: Phoenix
address: 402 W. Monroe St.
gers_id: 13c361f2-63eb-45bd-aae4-c5a7f307f5d1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07949423
lat: 33.45061222
eave_height_m: 8.5
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000746.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000746.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000746
sculpt: sculpt.py
anchor:
  lon: -112.07949423
  lat: 33.45061222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000310000001b947a6011055cc08d672b8ab2b940407ab3bc6111055cc026c45c52b5b94040e59425df11055cc091048651b5b94040e59425df11055cc0cdee247db5b940407ed7b15b15055cc0e530f378b5b940407ed7b15b15055cc0fd169d2cb5b94040fcbf8f0f1f055cc044dd0720b5b940403e810b0d1f055cc0f90fe9b7afb940403e2b1f381d055cc0b84e6dbaafb9404074cbb3371d055cc0bec92544afb9404039b302e81c055cc08f8d40bcaeb94040987620a11c055cc0facd69bbaeb94040f79562a21c055cc0cdb79965aab94040f2d82a1c1c055cc0cdb79965aab94040bc38961c1c055cc026d588aaa9b940401c5e10911a055cc09115b2a9a9b940400aae03311a055cc0fd55dba8a9b940400aae03311a055cc032f3d36eaab9404099deb4cf19055cc032f3d36eaab9404099deb4cf19055cc09d8f21b6aab94040cf7e49cf19055cc0f045c549abb94040cf7e49cf19055cc065564a2aaeb94040ca37dbdc18055cc065564a2aaeb94040ca37dbdc18055cc0be816ed4afb94040caf2bfa618055cc0be816ed4afb94040a02ef76e18055cc0be816ed4afb9404054837a4416055cc029c297d3afb940400700d8ca15055cc029c297d3afb940400700d8ca15055cc0c6da8420acb94040428e52ae15055cc0c6da8420acb94040428e52ae15055cc0f045c549abb94040428e52ae15055cc0559ba49eaab94040428e52ae15055cc061495e42aab94040b4ed0fef14055cc0f6083543aab94040b4ed0fef14055cc0b5334c6da9b940400366193d12055cc0dfb2f96ea9b940400366193d12055cc09748b3c3a9b940400366193d12055cc04402a150aab940401b35bade11055cc04402a150aab940401b35bade11055cc0f08d7cb9aab94040c7084db711055cc05bfcb7dcaab94040629f008a11055cc043160e29abb94040629f008a11055cc01ff87365abb940402dff6b8a11055cc031ed9bfbabb94040fd35b45c11055cc031ed9bfbabb9404092f58a5d11055cc09c6f44f7acb94040c7951f5d11055cc0e391d332adb9404050340f6011055cc08177f2e9b1b940401b947a6011055cc08d672b8ab2b94040
  bbox:
  - -112.0800208
  - 33.450483
  - -112.0791847
  - 33.4508511
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000746 — First Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1927 Spanish Colonial/Churrigueresque cast concrete block, U-shaped 100x100ft 2-story, gable asphalt roofs, faces south, dominant 5-story stepped tower with octagonal upper stories, Churrigueresque cast-stone entry, porthole gable windows, finials, arcaded walkway framing courtyard, classroom + meeting wings. Photo 1 viewed.

## Match decision

Chosen GERS `13c361f2-63eb-45bd-aae4-c5a7f307f5d1` v2, score 107.4, dist 0.0 m,
area 2280.0 m². point-in + name-sim; 2280m2 merged campus, U ranges shrunk inside footprint toward NRHP point; identity_held merged.
Anchor = footprint ring vertex-mean (-112.07949423, 33.45061222), never the NRHP point
(-112.07943760499995, 33.450644218000036). Mapillary not used — NPS text/photos
sufficient for form; identity uncertainty, where flagged, is recorded above.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on Phoenix-grid axes (u=east, v=north),
   roof forms per nomination; merged/oversize footprints shrunk to documented
   dimensions toward the NRHP point, bbox inside footprint.
2. Openings: flat dark strip-panels (sub-panels ≤1.1 m) proud of modelled wall
   planes with pale trim backing, dense regular rhythm on primary and secondary
   elevations; infilled openings as pale panels; no door/window overlap.
3. Refinement: bands/cornices, documented porches/porticos as open colonnades,
   towers/dormers/chimneys/signage only where documented (blank pale sign
   panels, no lettering).

Palette WALL [0.64, 0.57, 0.48, 1] / ROOF [0.4, 0.36, 0.32, 1] / dark glass accent, texture
`stone`, from documented materials in evidence above. Heights eave
8.5 m / total 21.0 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity_held merged, wing allocation inferred from footprint legs; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Merged-campus reallocation: U-plan shrunk from ~63x41 m to 30x31.8 m (documented 100x100 ft) around a courtyard (sanctuary east leg, tower, north classroom wing, west meeting leg), arcaded walkway added on both courtyard faces, cast-stone entry surround (pilasters+lintel) at south door, finials at gable corners, cast-concrete-block colour via wall factor. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
