---
nrhp_ref: '85002071'
name: Phoenix Seed & Feed Company
state: arizona
county: maricopa
city: Phoenix
address: 411 S. 2nd St.
gers_id: 4d1559b6-5b58-48cc-b623-3eb352e1a70a
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07087935
lat: 33.443917
eave_height_m: 7.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002071.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002071.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002071
sculpt: sculpt.py
anchor:
  lon: -112.07087935
  lat: 33.443917
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000059654bfb8b045cc0af9fb426ccb84040fd71569f86045cc04a647a1dccb8404080f44d9a86045cc0eb025e66d8b840405f6a3af18b045cc0fc3f3d6cd8b8404059654bfb8b045cc0af9fb426ccb84040
  bbox:
  - -112.0710438
  - 33.4437291
  - -112.0707155
  - 33.4441047
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002071 — Phoenix Seed & Feed Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

Brick warehouse ~100x140ft footprint, pitched-truss built-up roof, parapet stepped at gable walls, segmental-arch loading doors E front, concrete loading docks, pair segmental-arch gable ornament, no windows originally. Text+Photos read/viewed. Mapillary not used.

## Match decision

Chosen GERS `4d1559b6-5b58-48cc-b623-3eb352e1a70a` v3, score 37.3, dist 17.1 m,
area 1256.2 m², height 4.125949859619141, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
score37.3 name-sim Phoenix Feed & Seed, dist17.1m; identity held name convergence. Anchor = footprint ring vertex-mean (-112.07087935, 33.44391700),
never the NRHP point (-112.07053175099998, 33.44386687400004).

## Model / stages / palette / heights

1. Massing: explicit rects [(-15.1, 15.0, -20.6, 20.5, 7.8, 10.4, 'gable_v')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): All invented windows removed ('no windows originally'): blank N/S/W brick with pilasters, pair segmental-arch gable ornament as trim; only openings are 5 segmental-arch loading doors E (sub-panelled leaves) with concrete dock and stepped parapet.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.55, 0.32, 0.24, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Roof regression fixed per form/photos (pitched truss, parapet stepped at gable walls, pair segmental-arch gable ventilators): single 30 m-span axis-v gable slab replaced by two pitched-truss bays with E-W ridges (eave 7.9 m, ridge 9.7 m, valley between bays) inset behind true stepped gable parapets on E and W gable walls (5 steps per bay side, top 10.3 m, profile above roof slope); ventilator pairs moved from N/S walls to high in each E/W gable centre. Blank walls, pilasters, 5 E segmental-arch loading doors and dock unchanged; footprint/GERS/anchor unchanged.

Palette wall [0.55, 0.32, 0.24, 1] roof [0.78, 0.76, 0.7, 1] accent dark glass only, texture brick.
Heights eave 7.8 m / total 10.4 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002071 (Arizona az8-8, Maricopa)

Scores: 3/2/2.5/3/2.5 = 2.60
Verdict: HELD
Largest discrepancy: Invented regular windows on all elevations contradict 'no windows originally'; segmental-arch loading doors/docks are generic panels
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
Brick warehouse massing and stepped gable parapet blocks are present; pitched-truss roof, loading docks and gable ornament are weak. Identity-held name-convergence caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 2.5/3/3/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Identity-held name convergence; pitched-truss roof reads as huge hip/pyramid slab, stepped gable parapet lost
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Invented windows correctly removed: blank brick/pilasters, 5 segmental-arch E loading doors/dock and gable ornament trim are only openings. Roof silhouette dominates and contradicts stepped parapet photo. Regression: openings improved, roof/massing regressed vs documented form.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity-held name convergence caps footprint; two-bay pitched-truss roof/stepped gable parapets now correct but ventilators/loading doors small/schematic
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Red brick wall now renders; stage-6 roof regression fixed: two pitched-truss bays with E-W ridges/valley inset behind true stepped E/W gable parapets, ventilator pairs high in each gable centre, 5 segmental-arch loading doors + dock retained. Massing/features up from stage-5; identity cap still holds footprint. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Geometry changed vs stage-5 as noted; regression checked: regular bay rhythm, no overlap of pilasters/caps with glazing, no invented dormers/chimneys/signage lettering. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
