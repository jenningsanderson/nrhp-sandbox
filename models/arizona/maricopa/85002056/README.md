---
nrhp_ref: '85002056'
name: Fry Building-Baxter Block
state: arizona
county: maricopa
city: Phoenix
address: 146 E. Washington
gers_id: ca81dc88-fb78-477b-8da2-eb63e53bc5d7
overture_version: 1
status: finished
held_reason: null
lon: -112.07148813
lat: 33.44861219
eave_height_m: 9.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002056
sculpt: sculpt.py
anchor:
  lon: -112.07148813
  lat: 33.44861219
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000e5c2370392045cc06a6d1adb6bb940407a820e0492045cc04956348c71b94040a9458ebe93045cc0b4965d8b71b940401486b7bd93045cc0a4ada5db6db94040a87004a994045cc0a4ada5db6db940401fd214a694045cc0974c5f1965b9404086a3f50192045cc0c0cb0c1b65b94040e5c2370392045cc06a6d1adb6bb94040
  bbox:
  - -112.0715735
  - 33.4483978
  - -112.0714116
  - 33.4487777
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002056 — Fry Building-Baxter Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

2-story Victorian Commercial brick stores/offices 50x140ft, gable/low-slope parapet built-up roof, wood 1/1 double-hung windows, recessed entry/storefronts remodelled, facade deco rehabilitation. Text+Photos read/viewed. Mapillary not used.

## Match decision

Chosen GERS `ca81dc88-fb78-477b-8da2-eb63e53bc5d7` v1, score 90.0, dist 0.0 m,
area 564.5 m², height 11.2, sources ['OpenStreetMap', 'USGS Lidar'].
identity confident; L footprint two joined rects. Anchor = footprint ring vertex-mean (-112.07148813, 33.44861219),
never the NRHP point (-112.07144890499995, 33.44845873000003).

## Model / stages / palette / heights

1. Massing: explicit rects [(-7.7, 6.9, -23.5, 5.6, 9.6, 10.4, 'flat'), (-2.5, 6.9, 5.6, 18.1, 9.6, 10.4, 'flat')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Victorian S facade: 4 tall 1/1 windows with pediment caps, pilasters, dentilled cornice; deco stepped parapet + tablet + string course; recessed storefronts/entry sub-panelled clear of pilasters; low-slope gable roofs behind parapets (total 10.4m); sparse side/rear windows.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.55, 0.32, 0.24, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Long E street facade rhythm rebuilt per photo: 11 tall narrow 1/1 upper windows at regular ~2.65 m bays with pilasters/window caps (was 6 sparse), corner + far-end storefront sub-panels aligned under bays, small square ground window and side entry, blank wall between storefront groups; aligned rear-block E face continues rhythm with 5 upper windows, 3 storefront sub-panels, pilasters and awning/sign strip. S Victorian/deco facade, massing, footprint unchanged.

Palette wall [0.55, 0.32, 0.24, 1] roof [0.78, 0.76, 0.7, 1] accent dark glass only, texture brick.
Heights eave 9.6 m / total 10.4 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002056 (Arizona az8-8, Maricopa)

Scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Victorian/deco facade identity, recessed storefronts and gable/low-slope roof are genericised
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
2-story L brick commercial massing, regular upper windows and storefronts are credible and identity is confident, but facade ornament/deco rehabilitation and roof form do not reach pass quality.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3/3.5/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Victorian/deco facade confined to short end; long elevation windows sparse/X-shaped and wall colour not encoded
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Identity-confident L footprint, 2-story brick massing, pediment-capped tall windows, pilasters/dentilled cornice, deco parapet/tablet, recessed storefronts and low-slope gables improve stage-3. Photo long street facade rhythm is not convincingly reproduced in render; openings remain triangulated. Regression: sub-panels regular/no overlap, but facade detail does not reach pass.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Long E facade fixed (11 regular tall windows/pilasters) but window panes still X-triangulated and pale roof slab dominates; Victorian/deco short end schematic
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Red brick wall now renders; 11 tall 1/1 upper windows at regular ~2.65m bays with pilasters/caps and aligned storefront groups match photo rhythm (was 6 sparse); rear-block rhythm continues. Borderline pass: X-pane triangulation and oversized pale roof remain defects, but no category below 3.5 on this evidence. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Geometry changed vs stage-5 as noted; regression checked: regular bay rhythm, no overlap of pilasters/caps with glazing, no invented dormers/chimneys/signage lettering. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
