---
nrhp_ref: '85002074'
name: Storage Warehouse
state: arizona
county: maricopa
city: Phoenix
address: 429 W. Jackson
gers_id: 19fcc916-7c14-44e8-8d42-7fe7c29fd28a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07944204
lat: 33.44463474
eave_height_m: 12.0
total_height_m: 14.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002074
sculpt: sculpt.py
anchor:
  lon: -112.07944204
  lat: 33.44463474
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000cb57b89b16055cc08e1ebfb7e9b84040f4d6659d16055cc013c19371e7b8404077595d9816055cc08af72d84e6b84040a9e9697613055cc03d2cd49ae6b840408ba2ac8413055cc0169a35c2ecb840409059ac9715055cc081da5ec1ecb8404083914da816055cc02edc03beecb84040cb57b89b16055cc08e1ebfb7e9b84040
  bbox:
  - -112.0795079
  - 33.4445348
  - -112.0793129
  - 33.4447253
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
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

# 85002074 — Storage Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

3-story Neo-Classical Revival cast-concrete/stucco warehouse, flat built-up roof pediment front parapet sides, Greek Temple front 4 pilasters bracketed parapet, 15/25-light steel awning windows, recessed entry, 2 buildings. Text+Photos read/viewed. Mapillary not used.

## Match decision

Chosen GERS `19fcc916-7c14-44e8-8d42-7fe7c29fd28a` v1, score 105.5, dist 0.0 m,
area 370.9 m², height 12.3, sources ['OpenStreetMap', 'USGS Lidar'].
point-in complex Icehouse footprints; modelled chosen 18x21m temple-front block, adjoining building not modelled, identity_held complex. Anchor = footprint ring vertex-mean (-112.07944204, 33.44463474),
never the NRHP point (-112.07947141299996, 33.44469127600007).

## Model / stages / palette / heights

1. Massing: explicit rects [(-5.7, 11.8, -10.6, 9.8, 12.0, 13.4, 'flat')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Greek Temple front strengthened: 4 projecting pilasters with capitals/bases, entablature, bracketed parapet, strong triangular pediment (total 14.3m); W windows/entry only between pilasters, storefront overlap removed; sides/rear 1.0m steel windows sparse ground.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.85, 0.78, 0.66, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.85, 0.78, 0.66, 1] roof [0.78, 0.76, 0.7, 1] accent dark glass only, texture ashlar.
Heights eave 12.0 m / total 14.3 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002074 (Arizona az8-8, Maricopa)

Scores: 3/2.5/3/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: Greek Temple pediment front is weak and storefront glazing overlaps pilaster front; adjoining building omitted from complex
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
3-story stucco warehouse block with 4 temple pilasters and regular steel-window rhythm is recognisable; bracketed parapet/pediment and recessed entry weak. Complex identity-held caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Complex identity-held, adjoining building omitted; Greek Temple pediment/pilasters weak from render angle
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: 4 projecting pilasters/capitals/bases, entablature, bracketed parapet and triangular pediment strengthened; W openings only between pilasters, sides/rear steel windows sparse. Front remains schematic. Regression: storefront/pilaster overlap removed.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Complex identity-held, adjoining building omitted; Greek Temple pediment/pilasters weak from render angle
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Cream cast-concrete/stucco wall now renders; pediment/pilasters strengthened but front remains schematic. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
