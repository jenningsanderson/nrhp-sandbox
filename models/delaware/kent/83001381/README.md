---
nrhp_ref: '83001381'
name: Old Fire House
state: delaware
county: kent
city: Milford
address: Church Ave.
gers_id: fbdfe2fc-f9ce-4b27-aa34-f46c2915b839
overture_version: 4
status: held
lon: -75.43037244
lat: 38.914536680000005
eave_height_m: 7.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001381
anchor:
  lon: -75.43037244
  lat: 38.914536680000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002f14b01d8cdb52c092544bdf1075434053ed2eab8bdb52c02f3f26080d754340aeb195e189db52c0b87e55890d7543408ad816548adb52c01b947a60117543402f14b01d8cdb52c092544bdf10754340
  bbox:
  - -75.430427
  - 38.9143789
  - -75.4301132
  - 38.9145928
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001381 — Old Fire House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1692: built 1925 fire house/community center, 2-story brick, square with projecting 2-story entrance wing and stair tower on west side, flat roof with solar panels (1979), 12/12 windows replaced single-light, three vehicle doors north retained, two west doors filled brick/glass, Flemish bond, brick corbelled cornice capped pre-cast concrete, pre-cast door surrounds/signboards/keystones. Photo: projecting entrance wing with tall stair window and arched parapet centrepiece, main block upper windows, wide ground openings, long side elevation with regular windows.

MATCH: COMBINED split footprint: top candidate fbdfe2fc (score 36.5, dist 3.5 m, 126.4 m2) is the projecting entrance wing; second f75d3fa4 (score 33.7, dist 6.3 m, 195.7 m2) is the square main block east/south of it; together 322 m2 matching photo scale. Third candidate (489.6 m2) is neighbouring merged complex, rejected. Identity high by form+corner siting.
Chosen: fbdfe2fc-f9ce-4b27-aa34-f46c2915b839 v4, score 36.5, dist 3.5 m, area 126.4 m2, Overture height 6.173101425170898, name None, sources ['Microsoft ML Buildings'], evidence ['dist 3.5m']; f75d3fa4-ce4d-4ae6-ae39-dc4347d22a70 v4, score 33.7, dist 6.3 m, area 195.7 m2, Overture height 5.492059230804443, name None, sources ['Microsoft ML Buildings'], evidence ['dist 6.3m']. NRHP point [-75.43027285799997, 38.91457699500006] (never the anchor).
Anchor = primary footprint ring vertex-mean (-75.43037244, 38.914536680000005), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices/chimneys/porches/dormers as documented.

Heights: eave 7.2 m, total 8.0 m. Eave 7.2/parapet 8.0 m from 2-story civic photo; Overture heights 6.17/5.49 m are below parapet.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring. Footprint problem: ML split wing/main into two footprints; main outline stepped (forecourt notch NE of south block left open); orientation of vehicle doors inferred.

## Stage 5 fix (judge HELD, largest discrepancy: disjoint stepped blocks with open notch)

Main block rebuilt as one compact square block (u 5.6..20.3, v -18.8..-0.6) abutting the projecting entrance wing, filling the ML-outline notch; single parapet/roof/cornice band. North front redistributed to 3 regular bays with three retained vehicle doors under upper windows. Arched parapet centrepiece enlarged (stepped, top 8.8 m); solar panels rebuilt as prominent tilted stepped panel planes on support legs over main and wing roofs. Candidate 183,345 bytes / 1,216 triangles; render shows compact joined massing with no notch (painter renderer overpaints roof panels; panel geometry verified to y=8.96 m). `rounds/stage-5.gltf` byte-identical to candidate.

## Judge reviews

# Judge — 83001381

Final scores: 2.5/3.0/3.0/3.5/3.0 = 3.0
Verdict: HELD
Largest discrepancy: Compact square main block with projecting west entrance wing is rendered as disjoint stepped blocks with a large open notch/gap between wing and main.
footprintProblem: merged

Identity: confident by form/corner siting (SE Church Ave./S.W. Front St.) and combined split footprints; neighbouring merged complex correctly rejected.
Massing/roof 2.5: flat roofs/parapets correct, but the square main block plus projecting wing reads as two separated stepped slabs, not the compact photographed mass. Openings/bays 3.0: tall stair window, regular upper bays and filled west doors present; only two wide north vehicle openings modelled vs three retained north doors in text. Features 3.0: corbelled cornice band, signboard and stepped arched parapet centrepiece present but centrepiece is undersized; rooftop solar panels are flat sheds vs prominent tilted panel frames in photo. Materials/color 3.5: brick with pale pre-cast trim in code (renderer washes it tan); Flemish bond not legible. Footprint fit 3.0: ML split wing/main combined, stepped outline and inferred door orientation. Regression/detail: windows regular, no complexity regression; silhouette fails on wing/main junction.

Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cached NPS nomination text/photos.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.0/3.5/3.5/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Notch was filled by expanding the main block to about 14.7x18.2 m (well beyond its 195.7 m2 split footprint) with the wing projecting about 5.9 m, rather than a compact square block with modest wing projection.
footprintProblem: merged
Justification: Stage-5 fix verified (candidate.gltf byte-identical to rounds/stage-5.gltf): blocks now abut with no open notch, north front has 3 regular bays with three retained vehicle doors, arched parapet centrepiece enlarged, solar panels rebuilt as tilted stepped planes on legs (geometry to ~8.96 m; painter renderer overpaints them). Openings/bays 3.5 (tall stair window, regular upper/side bays, filled west doors, no irregularity regression), features 3.5 (cornice band, signboard, centrepiece, solar frames), materials/color 3.5 (brick, pale pre-cast trim). Massing/roof 3.0 and footprint fit 2.5: main block is rectangular and oversized versus the combined split footprints and the photographed square block, so silhouette/footprint still fail the pass bar. Identity high by form and corner siting; neighbouring merged complex correctly rejected.
