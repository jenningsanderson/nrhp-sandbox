---
nrhp_ref: '85002068'
name: Pay'n Takit
state: arizona
county: maricopa
city: Phoenix
address: 1402 E. Van Buren
gers_id: c22af8e0-97a8-401a-b189-1dedf31871a3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.05168154
lat: 33.45178529
eave_height_m: 5.2
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002068
sculpt: sculpt.py
anchor:
  lon: -112.05168154
  lat: 33.45178529
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006b56c73b51035cc0d31cb4b2d8b940407172bf4351035cc03f181d35cbb94040fd5305fe4b035cc0dadce22bcbb94040c19778f64b035cc08c5c8132d7b94040d26f5f074e035cc0741ab336d7b94040318fa1084e035cc0168e7b4ed5b9404042f45abf4f035cc0d4ccff50d5b940404e1542bd4f035cc0a99d06b1d8b940406b56c73b51035cc0d31cb4b2d8b94040
  bbox:
  - -112.051835
  - 33.4515128
  - -112.0515114
  - 33.4519256
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002068 — Pay'n Takit #13

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

1-story brick grocery 50x120ft doubled 1928 1->2 bays, wire-combed tan face-brick front, wood-truss built-up roof parapet, filled windows, remodelled storefront new awning, sign panel. Text+Photos read/viewed. Mapillary not used.

## Match decision

Chosen GERS `c22af8e0-97a8-401a-b189-1dedf31871a3` v2, score 90.0, dist 0.0 m,
area 1192.2 m², height 4.241863250732422, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
merged footprint 30x45m; modelled documented 15.2x36.6m at S point portion shrink, identity_held merged. Anchor = footprint ring vertex-mean (-112.05168154, 33.45178529),
never the NRHP point (-112.05179799999996, 33.451603343000045).

## Model / stages / palette / heights

1. Massing: explicit rects [(-14.1, 1.1, -28.5, 6.7, 5.2, 5.9, 'flat')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Doubled 2-bay storefront S (sub-panelled displays, central entry, bay-division pilaster), clerestory above awning, sign panel clear of glazing; side windows shown as filled infill panels, rear sparse.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.78, 0.62, 0.42, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.78, 0.62, 0.42, 1] roof [0.78, 0.76, 0.7, 1] accent dark glass only, texture brick.
Heights eave 5.2 m / total 5.3 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002068 (Arizona az8-8, Maricopa)

Scores: 3.5/2.5/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: Merged footprint shrunk to S portion; doubled 2-bay storefront/filled windows become 3 generic glazed panels plus clerestories
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
1-story tan-brick grocery bar, flat parapet roof and sign panel are correct in outline; awning and remodelled storefront detail weak. Identity-held merged caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged footprint shrunk to S documented portion; remodelled storefront detail schematic
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Doubled 2-bay S storefront with central entry/division pilaster, clerestory above awning, sign clear of glazing, filled side infill and sparse rear now match form. Long bar remains plain. Regression: 3 generic panels/clerestory confusion removed.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Merged footprint shrunk to S documented portion; remodelled storefront detail schematic
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Tan face-brick wall now renders; sign panel/awning read, merged shrink unchanged. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
