---
nrhp_ref: '79000425'
name: Casa Grande Woman's Club Building
state: arizona
county: pinal
city: Casa Grande
address: 407 N. Sacaton St.
gers_id: 61c9b9d1-a5f5-4c59-ad84-2593f5ab2d02
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.75497175
lat: 32.87938298
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000425.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000425.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000425
sculpt: sculpt.py
anchor:
  lon: -111.75497175
  lat: 32.87938298
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000041d47d0052f05bc0ce55f31c91704040a699ee7552f05bc08619bf95917040406a08d85853f05bc0f850a2258f7040409049eb1450f05bc0ca7c51cc8b70404037ed180d4ff05bc0b1d2eea18e70404000cee6cc51f05bc0442a31749170404041d47d0052f05bc0ce55f31c91704040
  bbox:
  - -111.7550871
  - 32.8792663
  - -111.7548249
  - 32.8794429
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000425 — Casa Grande Woman's Club Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

1924 plain Pueblo-style local cobble-stone Woman's Club, roughly rectangular, main meeting-room/stage block towers over front wing, three-bay facade covered central porch concrete lintel two glass doors (inventory: three glass doors), flat-arch 12-light windows, flat roof low parapet, chimney near south corner, 20ft meeting ceiling, front porch ~11.5x17.5ft.

## Match decision

Chosen GERS `61c9b9d1-a5f5-4c59-ad84-2593f5ab2d02` v1, score 32.7, dist 7.3 m,
area 239.5 m², sources OpenStreetMap, USGS Lidar. nearest 7.3m score 32.7 margin 16.8; 240m2 vs documented 3515sqft; assumptive identity_held.
Anchor = footprint ring vertex-mean (-111.75497175, 32.87938298), never the NRHP point
(-111.75475319099996, 32.87938001200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.02, 0.98, 0.02, 0.98) of footprint extents
   (-8.39, 13.47, -6.96, 4.27) m, u at -31.2°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

5. Fix round (stage-5, judge HELD): single wide door replaced by three glass doors, 12-light (3x4) muntin grids on front windows, flat roofs as inset slabs with parapet walls (no sloped planes), porch concrete lintel beam, tall side windows restricted to meeting block walls; footprint still smaller than documented area.

Palette WALL [0.6, 0.52, 0.43, 1] texture `stone` (documented material), ROOF [0.45, 0.38, 0.31, 1],
ACCENT [0.3, 0.38, 0.42, 1]. Heights eave 4.4 m / total 7.0 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 79000425 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: assumptive footprint 240 m2 vs documented 3515 sq ft (~326 m2); tall meeting block/front wing compressed
footprintProblem: too-small

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Cobble-stone Pueblo massing with taller rear meeting block, lower front wing, flat parapet roofs, central covered porch and south chimney matches evidence in outline. Single wide door replaces two/three glass doors; flat roofs read as sloped planes in render; 12-light windows are plain panes.

## Regression / detail check
Regression/detail: three-bay facade regular; chimney present as documented; porch lintel/piers simplified, no invented dormers.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix); candidate.gltf (=stage-5) render compared with stage-3 render and nomination text/photos in cache-az4-1. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: assumptive footprint 240 m2 vs documented 3515 sq ft (~326 m2); tall meeting block/front wing compressed
footprintProblem: too-small

### Critique
Three glass doors replace single wide door, 12-light (3x4) muntin grids, flat roofs as inset slabs with parapet walls (no sloped planes), porch concrete lintel, tall windows restricted to meeting block; cobble-stone Pueblo massing/chimney match.

### Regression / detail check
vs stage-3: door/window detail corrected without irregularity, three-bay rhythm regular, chimney documented, no invented dormers.

## Re-judge after stage-5 fix (separate critical judge, not sculptor)

Candidate render (= rounds/stage-5.gltf, byte-identical) compared with nomination Section 7/photos in cache-az4-1 and with stage-3 render for regression. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: assumptive footprint 240 m2 vs documented 3515 sq ft (~326 m2); tall meeting block/front wing compressed
footprintProblem: too-small

Three glass doors replace the single wide door, 12-light muntin grids added, flat roofs are now inset slabs with parapet walls rather than sloped planes, porch concrete lintel present, tall side windows restricted to meeting block. Cobble-stone Pueblo massing, taller rear block, lower front wing and south chimney match Section 7/photos.

Regression/detail: three-bay facade regular, chimney as documented, no invented dormers; no evidenced feature deleted. Footprint compression unchanged.
