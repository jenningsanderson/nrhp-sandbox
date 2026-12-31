---
nrhp_ref: '85002059'
name: Heard Building
state: arizona
county: maricopa
city: Phoenix
address: 112 N. Central
gers_id: cb368fea-ddbe-48f9-86db-7d405fddfb1c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07421386
lat: 33.44969882
eave_height_m: 27.5
total_height_m: 27.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002059
sculpt: sculpt.py
anchor:
  lon: -112.07421386
  lat: 33.44969882
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000efaa07ccc3045cc0d04df62a8db940409ee9ca0cc0045cc0764aac318db94040b8f589f2bb045cc00b0a83328db94040f3b116fabb045cc01458a59993b94040f5c6ffd3c3045cc07965cd7e93b94040efaa07ccc3045cc0d04df62a8db94040
  bbox:
  - -112.0744524
  - 33.4496206
  - -112.0739714
  - 33.4498169
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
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

# 85002059 — Heard Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

7-story Chicago/Commercial reinforced-concrete/steel office 75x150ft, white glazed brick, glazed-tile ornament, flat built-up roof, steel casement wire-glass windows, recessed entry new canopies/storefronts, Moderne 1937 facade remodel. Text+Photos read/viewed; photo shows vertical piers/banded windows. Mapillary not used.

## Match decision

Chosen GERS `cb368fea-ddbe-48f9-86db-7d405fddfb1c` v1, score 36.9, dist 3.1 m,
area 954.7 m², height 30.5, sources ['OpenStreetMap', 'USGS Lidar'].
score36.9 margin7.5, dims converge 44.7x21.7 vs 45.7x22.9; identity confident-ish held. Anchor = footprint ring vertex-mean (-112.07421386, 33.44969882),
never the NRHP point (-112.07393987799998, 33.449790051000036).

## Model / stages / palette / heights

1. Massing: explicit rects [(-21.8, 22.3, -7.0, 12.9, 27.5, 28.6, 'flat')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Upper steel casements reduced to 1.0m panels between S piers (10 bays x 6 floors), sparser N/E/W; glazed-tile spandrel bands + pier strips; Moderne streamlined band and rounded-corner entry canopy; storefronts sub-panelled clear of entry/piers.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.9, 0.88, 0.82, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.9, 0.88, 0.82, 1] roof [0.78, 0.76, 0.7, 1] accent dark glass only, texture ashlar.
Heights eave 27.5 m / total 27.6 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002059 (Arizona az8-8, Maricopa)

Scores: 4/3/2.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Glazed-tile ornament and Moderne facade remodel are absent; dense generic bowtie windows overwhelm vertical piers
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
7-story white glazed-brick slab massing, height and banded/vertical window rhythm are strong; entry canopy present. Identity-held (score/margin) caps footprint below pass despite converging dims.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 4/3.5/3/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity-held score/margin caps footprint; glazed-tile ornament/Moderne remodel still schematic
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: 7-story slab, vertical piers, 10x6 upper casement sub-panels, glazed-tile spandrel/pier strips, streamlined band and rounded entry canopy are strong. Ornament is bands not tile detail. Regression: dense bowtie overwhelm reduced, storefronts clear of piers/entry.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 4/3.5/3/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity-held score/margin caps footprint; glazed-tile ornament/Moderne remodel still schematic
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: White glazed-brick wall now renders; vertical piers/banded windows read at height. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
