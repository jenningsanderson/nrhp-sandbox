---
nrhp_ref: '85002069'
name: Pay'n Takit
state: arizona
county: maricopa
city: Phoenix
address: 1012 N. 7th Ave.
gers_id: 96d536e0-83a3-48cd-97ea-a3ce612d36cb
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0828809
lat: 33.45910062
eave_height_m: 5.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002069.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002069.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002069
sculpt: sculpt.py
anchor:
  lon: -112.0828809
  lat: 33.45910062
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000039fc242d4b055cc095e6a095c5ba4040f43c6eae50055cc0cb6f2c83c5ba40400c7f3caa50055cc05bac4d08c2ba4040513ef3284b055cc0bae2981bc2ba404039fc242d4b055cc095e6a095c5ba4040
  bbox:
  - -112.0830494
  - 33.4590464
  - -112.0827124
  - 33.4591548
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

# 85002069 — Pay'n Takit #5

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

1-story Spanish Colonial Revival brick/stucco grocery 37x102ft, gable clay-tile roof, plate-glass triplets, arched recessed storefront windows, side S entry, residential quality. Text+Photos read/viewed; photo two large arches + awning bay. Mapillary not used.

## Match decision

Chosen GERS `96d536e0-83a3-48cd-97ea-a3ce612d36cb` v1, score 35.0, dist 5.0 m,
area 366.2 m², height 7.0, sources ['OpenStreetMap', 'USGS Lidar'].
score35 margin5.2 dims converge 31.3x12 vs 31.1x11.3; identity held. Anchor = footprint ring vertex-mean (-112.08288090, 33.45910062),
never the NRHP point (-112.08276930199997, 33.459002971000075).

## Model / stages / palette / heights

1. Massing: explicit rects [(-15.4, 15.4, -4.6, 5.8, 5.4, 7.6, 'gable_u')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Front: exactly two large arch recesses with plate-glass triplet sub-panels, pilasters between, awning bay + side entry at E end; sides/rear sparse single windows, seven-arch generic rhythm removed.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.85, 0.78, 0.66, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.85, 0.78, 0.66, 1] roof [0.62, 0.3, 0.2, 1] accent dark glass only, texture stucco.
Heights eave 5.4 m / total 7.6 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002069 (Arizona az8-8, Maricopa)

Scores: 3.5/2.5/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Seven generic arches on every long elevation replace photo's two large arches, plate-glass triplets and side entry
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
Long gable clay-tile stucco grocery massing and awning bay are right; arched recessed storefront rhythm is over-applied to rear/sides. Identity-held caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity-held caps footprint; two-arch front still reads as multiple dark groups in render
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Exactly two large arch recesses with plate-glass triplets, pilasters, awning bay/side entry and sparse sides/rear replace seven-arch rhythm; gable clay-tile massing correct. Arch sub-panels X-triangulated. Regression positive, no rear arch repetition.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity-held caps footprint; two-arch front still reads as multiple dark groups in render
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Cream stucco wall + clay-tile roof now render; arches present but subdivided. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
