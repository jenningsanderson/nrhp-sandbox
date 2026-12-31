---
nrhp_ref: '85002054'
name: Copeland & Tracht Service Station
state: arizona
county: maricopa
city: Phoenix
address: 1702 W. Van Buren
gers_id: 62c22a99-bae7-4cbf-8bf3-880720d57504
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.09590885
lat: 33.4515351
eave_height_m: 3.9
total_height_m: 4.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002054.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002054.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002054
sculpt: sculpt.py
anchor:
  lon: -112.09590885
  lat: 33.4515351
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000082ed163724065cc0d4a9e111cbb94040c586b88322065cc00f666e19cbb940404e25a88622065cc02cd505bcccb940400b8c063a24065cc0f11879b4ccb9404082ed163724065cc0d4a9e111cbb94040
  bbox:
  - -112.0959611
  - 33.4515097
  - -112.0958566
  - 33.4515605
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002054 — Copeland & Tracht Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

1935 1-story Streamlined Modern service station 25x16ft CMU/stucco, flat roof parapet, horizontal relief bands at parapet, rounded-corner steel/stucco canopy, central entry, 4-light steel awning storefront. Text not digitized; form in Photos PDF. Mapillary not used.

## Match decision

Chosen GERS `62c22a99-bae7-4cbf-8bf3-880720d57504` v1, score 32.6, dist 7.4 m,
area 53.2 m², height 4.6, sources ['OpenStreetMap', 'USGS Lidar'].
assumptive nearest 7.4m <=25m Van Buren road, dims converge 9.7x5.6 vs 7.6x4.9ft-form; identity_held. Anchor = footprint ring vertex-mean (-112.09590885, 33.45153510),
never the NRHP point (-112.09591152899998, 33.45162706900004).

## Model / stages / palette / heights

1. Massing: explicit rects [(-4.7, 4.7, -2.6, 1.7, 3.9, 4.4, 'flat')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Rounded-corner canopy (slab + cylindrical corners + columns), central entry flanked by 4-light storefront sub-panels, three horizontal relief bands; sides/rear single small openings, generic panels removed.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.9, 0.88, 0.82, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.9, 0.88, 0.82, 1] roof [0.78, 0.76, 0.7, 1] accent dark glass only, texture stucco.
Heights eave 3.9 m / total 4.0 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002054 (Arizona az8-8, Maricopa)

Scores: 3/2.5/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Rounded-corner canopy and central entry/4-light storefront are simplified to a slab and two generic panels
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
Small 1-story flat-parapet Streamlined Modern station massing and white stucco palette are right; horizontal relief bands and canopy curvature are not. Assumptive identity-held match caps footprint below pass.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Assumptive identity-held match; rounded canopy/central 4-light storefront still simplified, side X-window oversized
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Streamlined massing, relief bands, rounded-corner canopy on columns and central entry flanked by 4-light sub-panels are present. Canopy curvature barely legible, one side opening dominates. Regression: generic panels mostly removed, no overlap; no signage lettering/chimney invented.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Assumptive identity-held match; rounded canopy/central 4-light storefront simplified, side X-window oversized
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: White stucco wall now renders; Streamlined bands/canopy read, identity cap unchanged. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
