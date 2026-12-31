---
nrhp_ref: '85002063'
name: Knights of Pythias Building
state: arizona
county: maricopa
city: Phoenix
address: 829 N. 1st Ave.
gers_id: 233d983e-6b43-47ec-955d-23e24cb07de0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07480922
lat: 33.45758295
eave_height_m: 8.4
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002063
sculpt: sculpt.py
anchor:
  lon: -112.07480922
  lat: 33.45758295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ed28ce51c7045cc0b5f3476293ba4040f74e1608cc045cc0b5f3476293ba4040f74e1608cc045cc002637d0393ba4040f74e1608cc045cc0634914b58fba4040ed28ce51c7045cc0634914b58fba4040f949b54fc7045cc0f081c24593ba4040ed28ce51c7045cc0b5f3476293ba4040
  bbox:
  - -112.0749531
  - 33.4575106
  - -112.074665
  - 33.4576228
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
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

# 85002063 — Knights of Pythias Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

2-story Spanish Colonial Revival brick hall/stores 50x130ft, gable shingle roof, paned 2nd-floor windows recessed sides with quoins/pilasters front, recessed entry, 2 storefront bays + S entry, cast stone/KofP emblem over S door. Text+Photos read/viewed; photo 3 upper window groups, arched ground openings. Mapillary not used.

## Match decision

Chosen GERS `233d983e-6b43-47ec-955d-23e24cb07de0` v1, score 90.0, dist 0.0 m,
area 331.6 m², height 2.9, sources ['OpenStreetMap', 'USGS Lidar'].
footprint 26.8x12.4 vs form 15.2 wide x39.6 deep; front W short side, depth truncated/merged flagged. Anchor = footprint ring vertex-mean (-112.07480922, 33.45758295),
never the NRHP point (-112.07473486499998, 33.45753963800007).

## Model / stages / palette / heights

1. Massing: explicit rects [(-13.2, 13.1, -7.8, 4.2, 8.4, 10.2, 'gable_u')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Red tile gable replaced by muted shingle gable (ridge 9.7m); W front 3 paired upper window groups with arched surrounds, 2 arched ground bays sub-panelled, recessed entry + emblem disc + quoin pilasters; sides sparse arched openings, rear minimal.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.55, 0.32, 0.24, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.55, 0.32, 0.24, 1] roof [0.42, 0.38, 0.34, 1] (shingle) accent dark glass only, texture brick.
Heights eave 8.4 m / total 9.7 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002063 (Arizona az8-8, Maricopa)

Scores: 3/2.5/3/2.5/2 = 2.60
Verdict: HELD
Largest discrepancy: Depth truncated (26.8x12.4m vs 50x130ft) and red tile gable roof/openings contradict photo's 3 upper window groups and arched ground bays
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
2-story brick hall massing and W quoin pilasters are present, but KofP emblem, recessed entry/storefronts and shingle roof are missing/wrong colour. Merged/truncated footprint caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3/3/3.5/3/2 = 2.90
Verdict: HELD
Largest discrepancy: Depth truncated/merged (26.8x12.4m vs 50x130ft); shingle gable dominates squat hall
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Red tile correctly replaced by muted shingle gable; W 3 paired upper groups, arched ground bays, recessed entry/emblem/quoin pilasters present. Front is short end and side openings sparse. Regression: arched rhythm elevation-specific, no generic panels, emblem is disc not lettering.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: Depth truncated/merged (26.8x12.4m vs 50x130ft); shingle gable dominates squat hall
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Red brick wall + grey-brown shingle roof now render; quoins/emblem schematic, depth defect unchanged. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
