---
nrhp_ref: '85002049'
name: Brown's Pharmacy
state: arizona
county: maricopa
city: Phoenix
address: 1000 E. Pierce
gers_id: 6edd2e0c-fc01-487a-95f1-b05eaaf0a828
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0603488
lat: 33.45609195
eave_height_m: 4.6
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002049.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002049.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002049
sculpt: sculpt.py
anchor:
  lon: -112.0603488
  lat: 33.45609195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005ac63ce1db035cc09b560a815cba40408a61e2eadb035cc0ea5e27f565ba4040d06630a1dd035cc06de11ef065ba4040a0cb8a97dd035cc01ed9017c5cba40405ac63ce1db035cc09b560a815cba4040
  bbox:
  - -112.0604022
  - 33.4559474
  - -112.0602954
  - 33.4562365
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002049 — Brown's Pharmacy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

1929 1-story L-shaped 60x50ft brick/stucco Spanish Colonial Revival grocery/pharmacy, flat roof clay-tile trim, diagonal corner entry iron gate, metal canopies, large display windows, green/black glazed tile below windows, pilasters. Text not digitized; form in Photos PDF. Mapillary not used.

## Match decision

Chosen GERS `6edd2e0c-fc01-487a-95f1-b05eaaf0a828` v1, score 90.0, dist 0.0 m,
area 309.5 m², height 5.3, sources ['OpenStreetMap', 'USGS Lidar'].
footprint 9.9x32m vs form L 18x15m dims mismatch flagged; point-in-footprint identity held for judge. Anchor = footprint ring vertex-mean (-112.06034880, 33.45609195),
never the NRHP point (-112.06035081399995, 33.455949876000034).

## Model / stages / palette / heights

1. Massing: explicit rects [(-4.8, 4.8, -14.8, 15.8, 4.6, 5.2, 'flat')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): L-plan modelled within footprint (south bar + west north wing, NE notch, clay-tile parapet trim); diagonal SE corner entry wall/door with iron gate, canopies S/E, display windows sub-panelled on S/E south bar only, glazed-tile wainscot, pilasters with light globes; sparse W/notch/north windows.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.85, 0.78, 0.66, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.85, 0.78, 0.66, 1] roof [0.62, 0.3, 0.2, 1] (clay-tile trim; flat roof trim) accent dark glass only, texture stucco.
Heights eave 4.6 m / total 4.7 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002049 (Arizona az8-8, Maricopa)

Scores: 3/2.5/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: Footprint/model is a 9.9x32m narrow bar, not the documented L-shaped 60x50ft building, and diagonal corner entry is absent
footprintProblem: too-small

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
Flat roof, canopy and glazed-tile wainscot hint at Spanish Colonial Revival pharmacy, but L plan, diagonal entry/iron gate, clay-tile trim and display-window rhythm are not convincingly modelled. README identity-held/dims-mismatch caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3/3/3/2 = 2.90
Verdict: HELD
Largest discrepancy: L-plan/diagonal entry now present but stretched in 9.9x32m bar vs documented L 60x50ft; identity/dims mismatch remains
footprintProblem: too-small

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Stage-5 L massing, diagonal SE entry/gate, canopies, glazed-tile wainscot and S/E display sub-panels improve identity; render still elongated, entry not legible at map scale, sparse secondary windows. Regression: bowtie/X triangulation still visible in some sub-panels, but no overlap with storefront/signage and rhythm is elevation-specific vs stage-3.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: L-plan/diagonal entry stretched in 9.9x32m bar vs documented L 60x50ft; identity/dims mismatch remains
footprintProblem: too-small

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Cream stucco wall now renders; glazed-tile wainscot/canopies present but diagonal entry still not legible at map scale. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
