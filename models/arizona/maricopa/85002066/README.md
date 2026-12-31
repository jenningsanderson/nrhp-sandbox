---
nrhp_ref: '85002066'
name: Ong Yut Geong Wholesale Market
state: arizona
county: maricopa
city: Phoenix
address: 502 S. 2nd St.
gers_id: cec63240-6711-4767-b0b5-d01bffddca04
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07025381
lat: 33.44295749
eave_height_m: 7.4
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002066
sculpt: sculpt.py
anchor:
  lon: -112.07025381
  lat: 33.44295749
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000445d5ac37b045cc0ba49b148b8b84040cacffc2081045cc0ddc36f54b8b84040beae152381045cc0319af0a6b6b84040058c892881045cc075536fb2b2b84040b895b95480045cc0225514afb2b84040d1819b7b7e045cc0e09398b1b2b84040195f0f817e045cc0cc553daaabb840403e586bcd7b045cc0ba185ea4abb84040445d5ac37b045cc0ba49b148b8b84040
  bbox:
  - -112.0703832
  - 33.4427381
  - -112.0700539
  - 33.4431253
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002066 — Ong Yut Geong Wholesale Market

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

NPS Text+Photos BOTH not digitized. Substitute inference flagged: 2-story brick wholesale-market warehouse from name/address 502 S 2nd St, L footprint 30.6x42.8m h8.1, flat parapet roof, regular warehouse bays/loading openings inferred; no documented palette/features. Mapillary not used.

## Match decision

Chosen GERS `cec63240-6711-4767-b0b5-d01bffddca04` v1, score 90.0, dist 0.0 m,
area 940.7 m², height 8.1, sources ['OpenStreetMap', 'USGS Lidar'].
point-in-footprint score90; evidence substitute inference identity_held. Anchor = footprint ring vertex-mean (-112.07025381, 33.44295749),
never the NRHP point (-112.07019795399998, 33.44296783800007).

## Model / stages / palette / heights

1. Massing: explicit rects [(-11.7, 18.4, 0, 18.3, 7.4, 8.2, 'flat'), (3.2, 18.1, -24.1, 0, 7.4, 8.2, 'flat')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): INFERENCE KEPT FLAGGED (no digitized nomination): warehouse massing clarified with bay pilasters, corbelled cornice, loading docks + sub-panelled loading doors W/S, sparse upper windows; generic all-elevation panels removed. No documented features claimed.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.55, 0.32, 0.24, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.55, 0.32, 0.24, 1] roof [0.78, 0.76, 0.7, 1] accent dark glass only, texture brick.
Heights eave 7.4 m / total 7.5 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002066 (Arizona az8-8, Maricopa)

Scores: 2.5/2/1.5/2/2 = 2.00
Verdict: HELD
Largest discrepancy: No digitized nomination evidence: massing, openings, features and brick palette are substitute inference
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
L-shaped flat-parapet warehouse is plausible from footprint/name only; nothing documented can be verified against Section 7/photos. Inferred identity-held caps footprint and all categories.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 2.5/2.5/2/2/2 = 2.20
Verdict: HELD
Largest discrepancy: No digitized nomination evidence: all massing/openings/features/palette are substitute inference
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Stage-5 clarifies inferred warehouse with pilasters/cornice/loading docks/sub-panelled doors and removes generic panels, but nothing can be verified against Section 7/photos. Inferred identity caps all categories. Regression: complexity reduced, but added docks/cornice remain unevidenced.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 2.5/2.5/2/2/2 = 2.20
Verdict: HELD
Largest discrepancy: No digitized nomination evidence: all massing/openings/features/palette are substitute inference
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Red-brick wall factor now encoded, but palette is inferred with no documented evidence, so materials stays capped at 2; encoding an inferred colour is not evidence. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
