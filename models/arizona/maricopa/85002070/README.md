---
nrhp_ref: '85002070'
name: Pay'n Takit
state: arizona
county: maricopa
city: Phoenix
address: 1753--1755 W. Van Buren
gers_id: e9d5768b-7bf3-419b-8ca9-83b14d354eb7
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.09788966
lat: 33.45098237
eave_height_m: 6.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002070.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002070.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002070
sculpt: sculpt.py
anchor:
  lon: -112.09788966
  lat: 33.45098237
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000007ec1131f44065cc04ac851cab5b94040d89f1fa141065cc0c1406bd9b5b940402cb583b641065cc09e8da6c4bfb94040f57e486444065cc09255b6b4bfb940409c64f55844065cc0d6427f57bab940404e0cc9c944065cc083442454bab940405a2db0c744065cc08f0c8343b9b94040dd25715644065cc0e30ade46b9b94040a269e44e44065cc0b5087bc9b5b940407ec1131f44065cc04ac851cab5b94040
  bbox:
  - -112.0979485
  - 33.4508602
  - -112.0977557
  - 33.4511648
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002070 — Pay'n Takit #25

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

1.5-story brick grocery 50x~110ft, combed brick, truss built-up roof stepped parapet brick coping/surround, 2 central wood/glass doors, 2 display storefronts prism-glass toplights, wood awning side windows. Text+Photos read/viewed. Mapillary not used.

## Match decision

Chosen GERS `e9d5768b-7bf3-419b-8ca9-83b14d354eb7` v1, score 37.6, dist 2.4 m,
area 517.3 m², height 7.4, sources ['OpenStreetMap', 'USGS Lidar'].
score37.6 margin31.6 dims converge; identity held. Anchor = footprint ring vertex-mean (-112.09788966, 33.45098237),
never the NRHP point (-112.09794874499994, 33.45106789400006).

## Model / stages / palette / heights

1. Massing: explicit rects [(-2.8, 12.2, -13.3, 20.0, 6.2, 7.0, 'flat')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Stepped parapet as three front-only steps with coping/returns (roof slab removed); 2 display storefronts + 2 central doors + prism toplight sub-panels, wood awning; sides sparse windows, rear minimal.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.55, 0.32, 0.24, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.55, 0.32, 0.24, 1] roof [0.78, 0.76, 0.7, 1] accent dark glass only, texture brick.
Heights eave 6.2 m / total 7.0 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002070 (Arizona az8-8, Maricopa)

Scores: 3.5/2.5/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Stepped parapet raised centre reads as a roof slab; 2 doors/2 display storefronts with prism toplights are genericised
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
1.5-story brick grocery bar and parapet silhouette are credible; wood awning, coping/surround and toplights weak. Identity-held caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity-held caps footprint; stepped parapet/toplights still schematic
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Front-only three-step parapet with coping/returns replaces roof slab; 2 displays/2 central doors/prism toplight sub-panels and wood awning present, sides sparse/rear minimal. Steps weak at distance. Regression: no generic all-elevation panels or sign overlap.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity-held caps footprint; stepped parapet/toplights still schematic
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Red combed-brick wall now renders; parapet/toplights schematic. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
