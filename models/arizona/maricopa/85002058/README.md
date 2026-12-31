---
nrhp_ref: '85002058'
name: Hanny's
state: arizona
county: maricopa
city: Phoenix
address: 44 N. 1st St.
gers_id: 13ebadbb-a795-412e-b825-90426e48748c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07280637
lat: 33.44916617
eave_height_m: 13.8
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002058
sculpt: sculpt.py
anchor:
  lon: -112.07280637
  lat: 33.44916617
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000003c39f9e3ac045cc030e35c797fb94040cbdcd7dcac045cc0f1c3f7b479b940401bbd7559a7045cc098c0adbb79b94040047ba75da7045cc0d37602507bb94040993a7e5ea7045cc0132c0e677eb9404021d96d61a7045cc0898a822a7fb9404033164d67a7045cc0f426d0717fb940403f4e3d77a7045cc04e863eb37fb940408c5eb296a7045cc042aa72eb7fb9404092a8bcc2a7045cc03bd3951980b94040034af9ffa7045cc05948652f80b94040b39a09e1ac045cc0c4888e2e80b940403c39f9e3ac045cc030e35c797fb94040
  bbox:
  - -112.0730524
  - 33.4490267
  - -112.0727142
  - 33.4492244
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

# 85002058 — Hanny's

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

3-story International/Moderne concrete/stucco retail 100x70ft, flat built-up roof, fixed banded windows, recessed E/N entries with verandas, terrazzo storefront display windows, two cartouches, roof canopy with holes on pipe columns. Text read; Photos PDF not digitized. Mapillary not used.

## Match decision

Chosen GERS `13ebadbb-a795-412e-b825-90426e48748c` v2, score 38.1, dist 1.9 m,
area 678.3 m², height 18.4, sources ['OpenStreetMap', 'USGS Lidar'].
REASSIGNMENT: rejected nearest 16.2m2 sliver 0.3m; chose 678m2 31.4x21.9m at 1.9m converging documented 30.5x21.3m, score38.1; identity_held reassignment. Anchor = footprint ring vertex-mean (-112.07280637, 33.44916617),
never the NRHP point (-112.07269482699996, 33.44916047000004).

## Model / stages / palette / heights

1. Massing: explicit rects [(-22.7, 6.8, -15.2, 6.2, 13.8, 14.6, 'flat')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Banded Moderne windows as 0.92m sub-panels in continuous bands on E/N upper floors with spandrel bands; recessed E/N entries + terrazzo storefronts/bases; two cartouche discs; perforated roof canopy slab on pipe columns with dark perforation insets replacing solid block; S/W sparse.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.9, 0.88, 0.82, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.9, 0.88, 0.82, 1] roof [0.78, 0.76, 0.7, 1] accent dark glass only, texture stucco.
Heights eave 13.8 m / total 14.6 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002058 (Arizona az8-8, Maricopa)

Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Banded Moderne windows become generic bowtie panels on all elevations; cartouches and perforated roof canopy on pipe columns are blocky/absent
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
3-story flat-roof white retail block, veranda canopy and roof canopy give correct silhouette; recessed E/N entries and terrazzo storefronts are only approximated. Reassignment identity-held caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Reassignment identity-held; perforated roof canopy/cartouches blocky, banded windows still X-triangulated
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Banded Moderne sub-panels with spandrels on E/N, recessed entries/terrazzo storefronts, cartouche discs and pipe-column roof canopy address largest discrepancy. Roof canopy reads flush in render. Regression: S/W sparse, no storefront overlap, silhouette flat-roof correct.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Reassignment identity-held; perforated roof canopy/cartouches blocky, banded windows still X-triangulated
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: White concrete/stucco wall now renders; banded windows/verandas read, ornament blocky. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
