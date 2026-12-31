---
nrhp_ref: '85002052'
name: Chambers Transfer & Storage Co.
state: arizona
county: maricopa
city: Phoenix
address: 309 S. 4th Ave.
gers_id: 628d055f-302c-47ed-961b-386de9db342b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0785574
lat: 33.44472425
eave_height_m: 12.6
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002052.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002052.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002052
sculpt: sculpt.py
anchor:
  lon: -112.0785574
  lat: 33.44472425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002acd412b0b055cc06c859feef2b840402acd412b0b055cc08af72d84e6b84040c320faff02055cc08af72d84e6b84040c320faff02055cc06c859feef2b840402acd412b0b055cc06c859feef2b84040
  bbox:
  - -112.0788067
  - 33.4445348
  - -112.0783081
  - 33.4449137
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002052 — Chambers Transfer & Storage Co.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

1923 3-story+basement Spanish Colonial Revival reinforced-concrete warehouse 140x100ft, tan brick/plastered first floor, flat roof tile mansards, fixed steel 16/5-light windows, storefronts+warehouse W facade, wall niches, white art-stone trim, awnings. Text not digitized; form in Photos PDF. Mapillary not used.

## Match decision

Chosen GERS `628d055f-302c-47ed-961b-386de9db342b` v1, score 90.0, dist 0.0 m,
area 1939.8 m², height 16.6, sources ['OpenStreetMap', 'USGS Lidar'].
footprint 46x42m merged/oversize vs documented 42.7x30.5m; modelled documented dims shrink, flagged. Anchor = footprint ring vertex-mean (-112.07855740, 33.44472425),
never the NRHP point (-112.07872063499997, 33.44487819400007).

## Model / stages / palette / heights

1. Massing: explicit rects [(-21.3, 21.3, -15.2, 15.2, 12.6, 14.2, 'hip')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Huge red hip replaced by flat built-up roof inside shallow tile mansard perimeter (total 13.6m); W storefronts sub-panelled with awnings, plastered first floor, art-stone niches/trim; upper steel windows 1.0m, sparse ground openings elsewhere, no overlap.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.72, 0.55, 0.38, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.72, 0.55, 0.38, 1] roof [0.62, 0.3, 0.2, 1] accent dark glass only, texture brick.
Heights eave 12.6 m / total 13.6 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002052 (Arizona az8-8, Maricopa)

Scores: 2.5/3/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Huge red hipped tile roof replaces documented flat roof with tile mansards
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
3-story tan-brick block and regular steel-window rhythm are present, but roof form dominates incorrectly; niches, white art-stone trim, awnings and plastered first floor are missing/weak. Merged/oversize footprint caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3/3/3/2 = 2.90
Verdict: HELD
Largest discrepancy: Merged/oversize 46x42m footprint shrunk to documented 42.7x30.5m; upper windows sparse/small
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Huge red hip correctly replaced by flat roof inside shallow tile mansard; plastered first floor, niches/art-stone, awnings and W storefronts improve. Render windows still X-triangulated and rhythm thin for 16/5-light steel sash. Regression vs stage-3 is positive on roof/silhouette, no invented dormers/chimneys.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged/oversize 46x42m footprint shrunk to documented 42.7x30.5m; upper windows sparse/small
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Tan brick wall + terracotta tile-mansard roof now render; niches/awnings schematic. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
