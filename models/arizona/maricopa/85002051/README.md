---
nrhp_ref: '85002051'
name: Chambers Transfer & Storage Co.-Central Warehouse
state: arizona
county: maricopa
city: Phoenix
address: 15--39 E. Jackson
gers_id: c18065f4-8288-4811-a050-ff2d11f7e6e6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07321916
lat: 33.44470133
eave_height_m: 6.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002051
sculpt: sculpt.py
anchor:
  lon: -112.07321916
  lat: 33.44470133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000067f2cd36b7045cc030da3e3fe7b8404033e8df89b4045cc0c5991540e7b8404033e8df89b4045cc08fae2d97e8b84040d9b6836cb4045cc08fae2d97e8b84040d9b6836cb4045cc083a44fabe8b8404075560becb1045cc0186426ace8b8404075560becb1045cc0003cfdfbe7b840400ad1c6b6b1045cc0003cfdfbe7b840400ad1c6b6b1045cc042453069e7b8404070e18ad5b0045cc042453069e7b8404070e18ad5b0045cc0719582c9e8b84040633ec516a7045cc030d406cce8b84040f8fd9b17a7045cc024777d8bf3b8404027518ab1a7045cc08fb7a68af3b84040f2b0f5b1a7045cc0e23f38faf3b840405cd4dd2ba9045cc04e8061f9f3b840405cd4dd2ba9045cc04ef62a8df3b84040fcb1a437b7045cc06638f988f3b8404067f2cd36b7045cc030da3e3fe7b84040
  bbox:
  - -112.0736827
  - 33.4445571
  - -112.0726983
  - 33.4449456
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

# 85002051 — Chambers Transfer & Storage Co.-Central Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

1925 1.5-story cast-concrete/brick warehouse 120x250ft, pitched trusses, stepped parapets with cornice, casement clerestories, 15 entry/loading bays, prism-glass toplights. Text not digitized; form in Photos PDF. Mapillary not used.

## Match decision

Chosen GERS `c18065f4-8288-4811-a050-ff2d11f7e6e6` v2, score 90.0, dist 0.0 m,
area 3439.6 m², height 6.957983016967773, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
merged complex footprint 91x43m; modelled documented 76x34m main warehouse shrink within footprint, identity_held merged. Anchor = footprint ring vertex-mean (-112.07321916, 33.44470133),
never the NRHP point (-112.07290944899995, 33.444748238000045).

## Model / stages / palette / heights

1. Massing: explicit rects [(-38, 38, -14, 20, 6.4, 7.6, 'gable_u')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): 15 sub-panelled loading bays with pilasters, clerestory + prism toplight over each bay on S; sparse N/E/W clerestories/service doors; stepped parapet + cornice legible; generic all-elevation panels removed.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.68, 0.58, 0.48, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.68, 0.58, 0.48, 1] roof [0.78, 0.76, 0.7, 1] accent dark glass only, texture brick.
Heights eave 6.4 m / total 7.6 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002051 (Arizona az8-8, Maricopa)

Scores: 3.5/3/2.5/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged 91x43m complex footprint shrunk to documented warehouse; 15 entry/loading bays reduced to generic 10-bay rhythm
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
Long 1.5-story warehouse massing and loading pilasters/clerestories read correctly at distance, but pitched-truss/stepped-parapet silhouette and prism toplights are weak. Identity-held merged caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged 91x43m complex footprint shrunk to documented warehouse; pitched-truss roof reads as flat slab
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: 15 loading bays with pilasters/clerestories/prism toplights and stepped parapet now match form; massing is very flat/squat in render and truss silhouette weak. Regression: generic all-elevation panels removed, bay rhythm regular, no storefront overlap; signage none documented.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Merged 91x43m complex footprint shrunk to documented warehouse; pitched-truss roof reads as flat slab
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Tan-brown concrete/brick wall now renders; loading-bay rhythm regular, prism toplights/stepped parapet still weak. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
