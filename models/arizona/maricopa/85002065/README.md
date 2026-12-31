---
nrhp_ref: '85002065'
name: Grunow, Lois, Memorial Clinic
state: arizona
county: maricopa
city: Phoenix
address: 926 E. McDowell
gers_id: 9e405c60-67b2-4976-b0a4-678c450db742
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.06135384
lat: 33.46631949
eave_height_m: 8.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002065
sculpt: sculpt.py
anchor:
  lon: -112.06135384
  lat: 33.46631949
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000003000000180000003b6ef8ddf4035cc0a3df089cb6bb4040478fdfdbf4035cc07b3eb95cb3bb404095325f14f3035cc0ce3c1460b3bb404078d49810f3035cc0c53071f5adbb404013b30353f2035cc05af047f6adbb40409635fb4df2035cc022aef776a6bb40402d358ccced035cc0f2295b7fa6bb40402d358ccced035cc05204824aa6bb40407677f8c6eb035cc03ac2b34ea6bb40407677f8c6eb035cc004673a85a6bb4040b98f3754e7035cc0d4e29d8da6bb4040360d4059e7035cc078dbe09fadbb40409c37a9c3e5035cc0cbd93ba3adbb40409016c2c5e5035cc0340ef5bbb0bb4040667d6f78e6035cc00b8f47bab0bb40409cd54c08e7035cc076cf70b9b0bb40401953550de7035cc025a47f93b7bb4040c4488a23ea035cc01367a08db7bb404059086124ea035cc0b901fad8b8bb4040c7dfac77ee035cc0e98596d0b8bb40405c9f8378ee035cc09bcea9bfb9bb4040a7dfcf3af4035cc00c14c2b4b9bb4040b300b738f4035cc0cc5eb69db6bb40403b6ef8ddf4035cc0a3df089cb6bb404009000000bcd5ce8bee035cc0f72b5382b4bb4040985b1080ee035cc08a94c1acabbb4040740cc85eef035cc0cc553daaabbb4040f189d063ef035cc05fc1ec54afbb40407acc9b1eef035cc089409a56afbb4040628acd22ef035cc03969d086b2bb40407423d170ef035cc0a5a9f985b2bb404032625573ef035cc0a42df87eb4bb4040bcd5ce8bee035cc0f72b5382b4bb404005000000f33cb83beb035cc0a204a2ccabbb40406a9ec838eb035cc0bbcbeac2b4bb40403b06bf68ea035cc0260c14c2b4bb4040c4a4ae6bea035cc00d45cbcbabbb4040f33cb83beb035cc0a204a2ccabbb4040
  bbox:
  - -112.0618205
  - 33.4660123
  - -112.0608987
  - 33.4666061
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

# 85002065 — Grunow, Lois, Memorial Clinic

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

1&2-story Spanish Colonial Revival stucco clinic 260x210ft complex, hipped Spanish-tile roofs, 12-light steel awning windows, central 2-leaf bronze/glass entry, cast-stone Churrigueresque portal, courtyard, wrought-iron window grilles, 2-story rear W addition. Text+Photos read/viewed. Mapillary not used.

## Match decision

Chosen GERS `9e405c60-67b2-4976-b0a4-678c450db742` v2, score 112.4, dist 0.0 m,
area 4062.3 m², height 9.1, sources ['OpenStreetMap', 'USGS Lidar'].
complex footprint matches documented extent; modelled as joined courtyard wings shrink within footprint, identity_held complex. Anchor = footprint ring vertex-mean (-112.06135384, 33.46631949),
never the NRHP point (-112.06112055299997, 33.46613494300004).

## Model / stages / palette / heights

1. Massing: explicit rects [(-38, 34, -30, -17, 5.2, 7.4, 'hip'), (-38, -24, -17, 10, 5.2, 7.4, 'hip'), (20, 34, -17, 10, 5.2, 7.4, 'hip'), (-8, 10, 10, 27, 8.6, 10.6, 'hip'), (-38, -8, 10, 22, 5.2, 7.4, 'hip'), (10, 34, 10, 22, 5.2, 7.4, 'hip')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Courtyard depth: paving, fountain, columned arcade with tile shed roofs on all inner edges, inner windows distinct from outer; Churrigueresque portal with estipite pilasters/capitals, bronze entry sub-panels, niche, ornament discs, broken pediment, iron grilles; dense generic arches/storefront glazing removed, 1/2-story string course.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.85, 0.78, 0.66, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.85, 0.78, 0.66, 1] roof [0.62, 0.3, 0.2, 1] accent dark glass only, texture stucco.
Heights eave 8.6 m / total 10.6 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002065 (Arizona az8-8, Maricopa)

Scores: 3/2.5/3/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: Courtyard complex flattened to generic wings; Churrigueresque portal is a plain tower block and 1/2-story variation is weak
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
Hipped Spanish-tile courtyard wings, stucco palette and portal location give the right complex idea; 12-light windows, bronze entry and iron grilles are generic/absent. Complex identity-held caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Complex identity-held; portal/courtyard present but 1/2-story variation and portal ornament schematic, pediment to 12m vs stated total 10.6m
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Courtyard with paving/fountain/columned arcade/tile shed roofs, inner/outer window distinction, estipite portal/bronze entry/niche/grilles/broken pediment are major improvement. Wings read low/flat and portal small in render. Regression: dense generic arches removed; silhouette tile hips correct, no invented chimney/dormer.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Complex identity-held; portal/courtyard present but 1/2-story variation and portal ornament schematic, pediment to 12m vs stated total 10.6m
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Cream stucco wall + tile roof now render; Churrigueresque portal still schematic. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
