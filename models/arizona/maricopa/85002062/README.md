---
nrhp_ref: '85002062'
name: Hurley Building
state: arizona
county: maricopa
city: Phoenix
address: 536, 544--548 W. McDowell & 1601 N. 7th Ave.
gers_id: 241a08bf-987e-444a-beac-35d5eb083bcd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.08185206
lat: 33.46611149
eave_height_m: 5.4
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002062
sculpt: sculpt.py
anchor:
  lon: -112.08185206
  lat: 33.46611149
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000008e7f55e446055cc029386167afbb404011024ddf46055cc046e63686a5bb4040639236fa3d055cc093dfa293a5bb40409932cbf93d055cc02fec1ffaa4bb4040eec6cc4f3b055cc082ea7afda4bb4040b82638503b055cc07009c03fa5bb4040c6e061da37055cc0ed86c844a5bb4040841fe6dc37055cc0a3dcc71baabb40405a83f75539055cc0e59d4319aabb40405a83f75539055cc0af42ca4faabb404036d88aec39055cc01a83f34eaabb404036d88aec39055cc050de6c18aabb40402f88484d3b055cc0265fbf16aabb4040f9e7b34d3b055cc0d8310972abbb4040ed22f1973b055cc0d8310972abbb4040ed22f1973b055cc002278007abbb404034cc1a063d055cc0d8a7d205abbb404034cc1a063d055cc0f64ab43fabbb4040077aa86d43055cc0fc4fa335abbb4040c6b82c7043055cc0a6b5696cafbb40408e7f55e446055cc029386167afbb4040
  bbox:
  - -112.0824519
  - 33.4659722
  - -112.081534
  - 33.466291
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002062 — Hurley Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

1929 1-story 20thC Commercial/Deco brick stores 70x100ft, yellow face brick McDowell/7th Ave, brick parapet pilasters rising above, plate-glass storefronts, black vitrolite tile below windows/pilasters to awning, metal awning, clerestory, double doors. Text+Photos read/viewed. Mapillary not used.

## Match decision

Chosen GERS `241a08bf-987e-444a-beac-35d5eb083bcd` v2, score 90.0, dist 0.0 m,
area 1878.9 m², height 4.398642063140869, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
merged footprint 85x35m; modelled documented 30.5x21.3m at W/SW point portion shrink, identity_held merged. Anchor = footprint ring vertex-mean (-112.08185206, 33.46611149),
never the NRHP point (-112.08242584499999, 33.465995804000045).

## Model / stages / palette / heights

1. Massing: explicit rects [(-55.4, -24.9, -12.0, 8.1, 5.4, 6.1, 'flat')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Black vitrolite below S/W windows and on pilasters to awning height; clerestory sub-panels above awnings S/W, sparse N/E; plate-glass storefronts sub-panelled with double doors; pilasters above parapet + Deco stepped centre.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.8, 0.68, 0.45, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.8, 0.68, 0.45, 1] roof [0.78, 0.76, 0.7, 1] accent dark glass only, texture brick.
Heights eave 5.4 m / total 6.1 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002062 (Arizona az8-8, Maricopa)

Scores: 3.5/3/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged 85x35m footprint shrunk to documented portion; black vitrolite tile and clerestory/storefront detail are generic
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
1-story yellow-brick store block with parapet pilasters and plate-glass rhythm reads well; awning/double doors weak. Identity-held merged caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3.5/3/2 = 3.10
Verdict: HELD
Largest discrepancy: Merged 85x35m footprint shrunk to documented portion at point
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Black vitrolite below windows/pilasters, clerestory sub-panels above awnings, plate-glass/double doors, parapet pilasters and Deco centre now read. Long flat massing remains generic from rear. Regression: S/W evidenced rhythm, N/E sparse, no glazing/sign overlap.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: Merged 85x35m footprint shrunk to documented portion at point
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Yellow face-brick wall now renders; pilasters/storefronts/vitrolite band read, shrink/offset within merged footprint unchanged. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
