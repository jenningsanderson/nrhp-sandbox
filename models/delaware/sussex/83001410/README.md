---
nrhp_ref: '83001410'
name: Grier House
state: delaware
county: sussex
city: Milford
address: 301 Lakeview Ave.
gers_id: f7973ce0-f805-44e0-91f8-8fb168ed07d0
overture_version: 4
status: held
lon: -75.43482156666667
lat: 38.90905205
eave_height_m: 7.5
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001410.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001410.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001410
anchor:
  lon: -75.43482156666667
  lat: 38.90905205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000de9623bfd9db52c091ce650f59744340a910340bd9db52c01becf252567443401dc7b4dbd3db52c0a8c87c9b59744340824aa654d3db52c04ae0206b577443409506239bd0db52c091ce650f59744340ca8c124fd1db52c09c429da85b74434030833122d1db52c072f101cb5b74434018cb9992d1db52c0234e82925d74434000862f5dd2db52c00c546b065d744340d0a2d2e3d2db52c0291f27f15e744340cf882d98d3db52c0e7d374875e7443401dc7b4dbd3db52c040193e7d5f744340ec5685bcd4db52c0ffcd8b135f744340ede35762d4db52c08fbcbdb55d744340876066e9d4db52c0e230e24c5d744340524da48fd4db52c0dd5f3dee5b7443406f8e290ed6db52c019da4af95a74434057636424d6db52c05af7ea3e5b744340de9623bfd9db52c091ce650f59744340
  bbox:
  - -75.4351652
  - 38.9088844
  - -75.4346073
  - 38.9091641
publishable: false
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 69f5baa0-1398-4438-a026-3b667d9e7c99
  judge_agent: a8b2750a-467a-411f-8e49-3453b373564c
  fix_agent: b7f57bf3-b2af-4284-9dcc-1c9da3cb1f75
  rejudge_agent: af88a8d6-4a4d-447d-92ba-069531a4882a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001410 — Grier House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

2-story 5-bay center-hall frame Queen Anne/free-classic weatherboard on raised brick foundation, hip roof dormers rounded cornice heads, larger massive center dormer over projecting center bay, Palladian center window + tripart entrance, right 1st-floor bays combined Palladian, center 2-story portico paired fluted Ionic columns, porch continuing left around side (single Ionic), opposite 1-story porch large Doric columns. Photos pp.1,3 viewed (duplicate front views, portico, left porch, right porte-cochere).

Match decision: top candidate chosen, point-in-footprint, but 625.6m2 outline merges funeral-home additions west/south/east; modelled main house + porches only in east/north part of outline, additions excluded and flagged. Frame u=-20deg along NW front. Anchor unverified.

Identity confidence: high identity (point-in-footprint, corner lot) but poor footprint purity — merged additions. Chosen GERS f7973ce0-f805-44e0-91f8-8fb168ed07d0 v4,
score 90.0, dist 0.0 m, area 625.6 m2,
Overture height 5.089695453643799, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.43479515399997, 38.909018109000044] (never the anchor).
Anchor = footprint ring vertex-mean (-75.43482156666667, 38.90905205), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 7.5 m, total 11.8 m. Eave 7.5/hip ridge 11.2, chimney 11.8 from photos; Overture height 5.09 below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 fix (2026-12-30)
Judge's largest discrepancy addressed within the merged-footprint limit: oversized west porch (6.5 m deep slab) slimmed to a 2.7 m-deep side porch rooted at the house west wall with hipped roof, columns and rails; massive centre dormer enlarged (3.3 m wide, 2.7 m high); east porte-cochere trimmed and given a hipped roof. Merged funeral-home additions remain excluded/flagged; footprint purity unchanged. Render-checked: dormer and porte-cochere read at photo scale, no window-rhythm regression.

## Judge reviews

# Judge review — 83001410

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Merged 625.6m2 footprint: main house/porch extents (esp. oversized west porch) are not rooted in a pure house outline.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps). Pass bar: mean >=3.5, none <3, footprint >=3. Independent judge (did not sculpt); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination text/photos in cache-S2*.

Massing/roof: 2-story 5-bay block, hip roof and projecting centre bay broadly match photo, but west porch mass is too deep/long and centre dormer too small versus the massive photo dormer. Openings: Palladian centre/right-bay and regular sash rhythm plausible; side/rear inferred. Features: 2-story paired-column portico, balcony rail, side porch and porte-cochere all present. Materials: pale weatherboard, dark roof, raised foundation correct. Footprint fit below bar: outline merges funeral-home additions; model occupies only part and porch extents exceed any verified house outline.

Identity: high for the house itself (point-in-footprint, 301 Lakeview Ave corner lot) but footprint purity poor — merged additions, anchor unverified.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 4.0/3.5/4.0/3.5/2.5 = 3.5
Verdict: HELD
Largest discrepancy: Merged 625.6m2 footprint with funeral-home additions: house/porch extents still not rooted in a pure house outline, anchor unverified.
footprintProblem: merged
Justification: Stage-5 fixes verified in render+sculpt.py vs nomination photos/text: west porch slimmed to 2.7m-deep hipped side porch at the west wall, centre dormer enlarged to 3.3m wide reading at photo scale, east porte-cochere trimmed with hipped roof; no window-rhythm regression, Palladian centre/right bays, paired-column 2-story portico and rails retained. Side/rear openings remain sparse/inferred (upper only) and pale weatherboard/dark roof correct. Mean reaches 3.5 but footprint fit 2.5 is below the >=3 bar, so HELD. Identity high for the house (point-in-footprint, 301 Lakeview Ave); footprint purity poor, not wrong-building.
