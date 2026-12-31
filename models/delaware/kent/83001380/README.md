---
nrhp_ref: '83001380'
name: Mill House
state: delaware
county: kent
city: Milford
address: 414 NW Front St.
gers_id: 4e7aecdc-5035-4a7a-8ed8-82f81d175454
overture_version: 4
status: held
lon: -75.43411564285714
lat: 38.9131512
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001380
anchor:
  lon: -75.43411564285714
  lat: 38.9131512
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000b42791fc7db52c046d3d9c9e0744340b14f00c5c8db52c09d685721e5744340d47e6b27cadb52c0080bdddbe3744340dab4087bc9db52c0ec6d3315e2744340e146ca16c9db52c0dfbf7971e27443403403a61dc8db52c0a5c7a5e0df7443400b42791fc7db52c046d3d9c9e0744340
  bbox:
  - -75.4342956
  - 38.9130822
  - -75.4340285
  - 38.9132425
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001380 — Mill House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-170: late-18th-c. Georgian brick house, frame rear wing; original block side-hall 3-bay double-pile 2-story, tin gable roof, Flemish-bond facade/common-bond sides, T-shaped gable-end chimney, stone lintels with rusticated wooden keystones, recessed front door with transom, porch/bench recent, rear wing frame full 2 stories, weatherboard under asbestos siding. Photo: 3-bay brick facade, door right, chimney left gable, small porch.

MATCH: REASSIGNED/combined: top candidate e261ec76 (score 35.3, dist 4.7 m, 46.4 m2) is only the frame rear wing (u -12.8..-5.3, v 2.7..9.1 in facade frame); second candidate 4e7aecdc (score 29.8, dist 10.2 m, 120.3 m2) contains the brick main block (v 2.3..9.3 portion, aligned with rear wing) merged with the SE neighbour (v -7.8..2.3, NOT modelled). Both GERS in FOOTPRINTS; identity medium-high by alignment, 31.5 ft lot frontage, and form.
Chosen: 4e7aecdc-5035-4a7a-8ed8-82f81d175454 v4, score 29.8, dist 10.2 m, area 120.3 m2, Overture height 6.16117525100708, name None, sources ['Microsoft ML Buildings'], evidence ['dist 10.2m']; e261ec76-a2fa-4b52-9391-48c34e4f3c7d v4, score 35.3, dist 4.7 m, area 46.4 m2, Overture height 5.976905345916748, name None, sources ['Microsoft ML Buildings'], evidence ['dist 4.7m']. NRHP point [-75.43424319299999, 38.913075382000045] (never the anchor).
Anchor = primary footprint ring vertex-mean (-75.43411564285714, 38.9131512), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices/chimneys/porches/dormers as documented.

Heights: eave 6.0 m, total 8.6 m. Eave 6.0/ridge 8.6 m; Overture heights 5.98/6.16 m support eave, ridge from photo.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring. Footprint problem: main footprint merged with SE neighbour; only NW main portion modelled; rear wing is separate ML footprint with small gap.

## Stage 5 fix (judge HELD, largest discrepancy: frame wing in brick material across a gap)

Rear wing now pale weatherboard/asbestos (trim material, dark glazing panels) instead of brick, extended east across the ~0.9 m ML-footprint gap to abut the main block, wing ridge lowered to 6.9 m for the roof junction. Related: pale facade shutters, stone lintels with keystones and door transom added; invented NW-gable 3x2 window grid reduced to one column near the facade (photo); chimney rebuilt T-shaped in plan. Accent changed to dark glazing. Candidate 139,566 bytes / 912 triangles; render shows pale wing joined to brick main with dark wing windows. `rounds/stage-5.gltf` byte-identical to candidate.

## Judge reviews

# Judge — 83001380 Mill House (independent, KJ15)

Final scores: 3.5/3.0/3.0/3.0/3.0 = 3.1
Verdict: HELD
Largest discrepancy: Frame rear wing is modelled in the main block's brick material and sits across a ~0.9 m gap from it, so the documented brick-main/frame-wing composition does not read.
footprintProblem: merged

Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: medium-high, reassigned/combined — brick main block taken as the NW portion of merged footprint 4e7aecdc (SE neighbour excluded by an inferred split) plus separate rear-wing footprint e261ec76; alignment, 31.5 ft lot frontage and form support it, but the split is not independently verified.
Justification: Massing gets the 2-story 3-bay double-pile brick block, tin gable (ridge along facade), NW gable chimney and full-2-story rear wing, but the wing is detached by a gap and its roof junction is unresolved. Facade bay rhythm and SE door/NW chimney handedness match the 1980 photo; however shutters, stone lintels/rusticated keystones and door transom are absent, and the regular 3x2 NW-gable windows are invented and do not read in the render. Porch/stoop and chimney are present but the T-shaped stack is a plain box. Materials: brick/tin palette is right for the main block, wrong for the weatherboard/asbestos frame wing (same brick WALL/TEXTURE). Footprint fit is capped by the merged main footprint and inferred neighbour split. No regression/regularity problem beyond the invented gable grid; silhouette is broadly correct.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Brick main block is still only the inferred NW portion of a footprint merged with the SE neighbour, so the main/neighbour split is unverified.
footprintProblem: merged
Justification: Stage-5 fix verified (candidate.gltf byte-identical to rounds/stage-5.gltf) and addresses the largest discrepancy: rear wing is now pale weatherboard/asbestos abutting the brick main across the ML gap with lowered ridge, so brick-main/frame-wing composition reads; pale shutters, stone lintels with keystones, door transom added, invented NW-gable grid reduced to one column near facade, chimney rebuilt T-shaped in plan. Massing/roof 3.5, openings/bays 3.5 (3-bay facade, SE door/NW chimney handedness, regular wing bays, no regression), features 3.5, materials/color 3.5 (brick/tin main, pale frame wing). Footprint fit 3.0: merged main footprint and inferred split remain, wing extension crosses the footprint gap. Mean 3.4 is below the 3.5 pass bar. Identity medium-high by alignment, lot frontage and form; split not independently verified.
