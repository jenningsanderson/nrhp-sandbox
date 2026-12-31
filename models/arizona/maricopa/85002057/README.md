---
nrhp_ref: '85002057'
name: Gerardo's Building
state: arizona
county: maricopa
city: Phoenix
address: 421 S. 3rd St.
gers_id: 65ac9497-994d-4af9-932f-cdae1968148c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0696968
lat: 33.44333958
eave_height_m: 8.2
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002057
sculpt: sculpt.py
anchor:
  lon: -112.0696968
  lat: 33.44333958
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009b03047374045cc05c3cbce7c0b84040102b926577045cc06874acf7c0b8404046cb266577045cc0a50e97c1bdb84040d6a8876874045cc0228c9fc6bdb840409b03047374045cc05c3cbce7c0b84040
  bbox:
  - -112.0697874
  - 33.4432909
  - -112.069605
  - 33.4433889
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002057 — Gerardo's Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

2-story brick restaurant/rooms 50x50ft +1-story stucco wing, flat built-up roof stepped parapet, decorative corbelled brick at parapet and 2nd-floor line, wood double-hung, corner-recessed entry, metal signage under parapet, infilled storefront windows. Text+Photos read/viewed. Mapillary not used.

## Match decision

Chosen GERS `65ac9497-994d-4af9-932f-cdae1968148c` v1, score 90.0, dist 0.0 m,
area 179.9 m², height 8.6, sources ['OpenStreetMap', 'USGS Lidar'].
footprint 16.9x10.8 vs form 15.2x15.2; wing merged in footprint, flagged. Anchor = footprint ring vertex-mean (-112.06969680, 33.44333958),
never the NRHP point (-112.06961074199995, 33.44333367300004).

## Model / stages / palette / heights

1. Massing: explicit rects [(-8.2, 8.3, -5.2, 5.3, 8.2, 8.9, 'flat')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): 1-story stucco wing (east, trim/stucco walls, own parapet/roof) separated from 2-story brick main block; corner-recessed diagonal entry at junction with gate rail; infilled storefront panels + upper double-hung S main, corbelled bands, sign panel clear of windows, stepped parapet; sparse side/rear/wing windows.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.55, 0.32, 0.24, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.55, 0.32, 0.24, 1] roof [0.78, 0.76, 0.7, 1] accent dark glass only, texture brick.
Heights eave 8.2 m / total 8.9 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002057 (Arizona az8-8, Maricopa)

Scores: 3/2.5/3/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: 1-story stucco wing and corner-recessed entry are lost in merged/truncated footprint
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
2-story brick block, stepped parapet centre and sign panel are present; corbelled brick, infilled storefronts and wing massing are weak. Wing-merged footprint caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Wing merged in footprint; corner-recessed entry/corbelled brick/sign panel weak in render
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: 1-story stucco wing now separated from 2-story brick main, stepped parapet, infilled storefronts, upper double-hung and diagonal junction entry present. Entry/gate and corbelling are small/blocky. Regression: sparse side/rear/wing windows, sign clear of windows, no generic all-elevation rhythm.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Wing merged in footprint; corner-recessed entry/corbelled brick/sign panel weak in render
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Red brick wall now renders; corbelling/sign panel still schematic. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
