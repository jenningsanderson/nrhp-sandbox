---
nrhp_ref: '85002067'
name: Orpheum Theater
state: arizona
county: maricopa
city: Phoenix
address: 209 W. Adams
gers_id: 9b1e81d2-8974-4d18-b76c-418f42d8674c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07680774
lat: 33.44905597
eave_height_m: 19.5
total_height_m: 26.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002067.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002067.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002067
sculpt: sculpt.py
anchor:
  lon: -112.07680774
  lat: 33.44905597
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001700000052e630a9eb045cc059901c9f7fb9404044a2d0b2ee045cc0dc12149a7fb94040200bd121f0045cc01ed48f977fb940402c2cb81ff0045cc07fe8386d7cb94040976ce11ef0045cc086c54db27ab940406ded331df0045cc02220bafb77b94040446e861bf0045cc0003ca24275b94040e44e441af0045cc0a758350873b9404098eb7e5fed045cc024d63d0d73b94040b9e8bf62e8045cc06092ca1473b94040908653e6e6045cc01ed14e1773b9404025462ae7e6045cc0e2e0777874b94040d119bdbfe6045cc077a04e7974b94040251818c3e6045cc08b5473147bb940409cbe43f6e6045cc08b5473147bb94040fbdd85f7e6045cc04859750c7eb94040608f8994e6045cc0dd184c0d7eb94040f54e6095e6045cc0cbd534947fb94040bf0af0dde6045cc0776110fd7fb940408ac67f26e7045cc0b8acc26680b94040d7bc4ffae7045cc024edeb6580b940400c5de4f9e7045cc06bcdfba47fb9404052e630a9eb045cc059901c9f7fb94040
  bbox:
  - -112.0771565
  - 33.448823
  - -112.0765735
  - 33.449231
publishable: false
footprint_problem: merged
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

# 85002067 — Orpheum Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge after stage-6 fix; stage-6 fix candidate awaiting independent re-judge. No judge scores claimed.

## Evidence

1927 Spanish Colonial Revival theater 140x150ft, stucco, cast-stone ornament/relief parapet, Spanish-tile/built-up roofs, octagonal tower with beacon, wrought-iron work, cast-concrete balcony, glass ticket booth steel doors, marquee, remodeled N facade. Text+Photos read/viewed. Mapillary not used.

## Match decision

Chosen GERS `9b1e81d2-8974-4d18-b76c-418f42d8674c` v1, score 113.3, dist 0.0 m,
area 2253.8 m², height 16.8, sources ['OpenStreetMap'].
footprint 54x45 merged vs documented 42.7x45.7; auditorium+tower modelled within, identity_held merged. Anchor = footprint ring vertex-mean (-112.07680774, 33.44905597),
never the NRHP point (-112.07662155999998, 33.44913544900004).

## Model / stages / palette / heights

1. Massing: explicit rects [(-32, 19.7, -25.5, 16.5, 15.5, 17.5, 'gable_u'), (13.8, 21.5, 11.4, 19.1, 19.5, 23.5, 'hip')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).
5. Fix round (stage-5, addressing judge largest discrepancy; common defect: generic bowtie/X panels replaced by sub-panel openings ≤1.1 m, evidenced rhythm per elevation, no overlap with storefront glazing/signage): Auditorium roof lowered to low built-up slope behind relief parapet (muted tile); octagonal tower enlarged (r4.25, tile cap, beacon lantern), marquee enlarged with sign panel, balcony + iron rail, ticket booth; theatre walls mostly blank with sparse arch windows, entry arches sub-panelled.
6. Fix round 2 (stage-6, addressing re-judge materials-encoding defect): wall colour now encoded in glTF — `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)` so wall material carries `baseColorFactor` = WALL [0.85, 0.78, 0.66, 1] over light facade texture (was texture-only, no factor, wall colour did not render from glTF). Verified in candidate.gltf; rounds/stage-6.gltf = candidate. Geometry, footprint/GERS/anchor otherwise unchanged from stage-5.

Palette wall [0.85, 0.78, 0.66, 1] roof [0.58, 0.36, 0.27, 1] (muted Spanish tile / built-up) accent dark glass only, texture stucco.
Heights eave 19.5 m / total 26.2 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002067 (Arizona az8-8, Maricopa)

Scores: 3/2.5/3/3/2 = 2.70
Verdict: HELD
Largest discrepancy: Auditorium roof is an oversized red hip and octagonal tower/beacon is undersized; generic windows cover theatre walls
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
Theatre massing, marquee and NE octagonal tower are recognisable; cast-stone ornament, balcony, ticket booth and Spanish-tile/built-up roof distinction are weak. Merged footprint caps footprint.

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.

## Re-judge — stage-5 (separate re-judge, az8-8)

Final scores: 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged footprint; marquee/balcony/ticket booth not legible from render angle, cast-stone ornament schematic
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified identical to rounds/stage-5.gltf.

Critique: Auditorium roof lowered to low built-up slope behind parapet, octagonal tower/beacon enlarged, theatre walls mostly blank with sparse arches, entry sub-panels. Tower is correct silhouette (beacon, not spire/statue). Regression: generic theatre windows removed; signage panel only, no lettering.

Materials encoding: wall baseColorFactor NOT encoded in stage-5 glTF (wall material is texture-only, no baseColorFactor; roof/trim/accent baseColorFactors are encoded). README palette was checked, but wall colour does not render from glTF factor, capping materials/color at 3 (2 for inferred 85002066). Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-5 note, stage-5 render, and stage-3 regression (sub-panel openings, elevation-specific rhythm, overlap, silhouette details; signage lettering not modelled, no invented dormers/chimneys except photo-flagged chimney where noted).

## Re-judge round 2 — stage-6 (separate re-judge, az8-8)

Final scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Merged footprint; marquee/balcony/ticket booth not legible from render angle, cast-stone ornament schematic
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred caps footprint below pass as before; candidate.gltf verified byte-identical to rounds/stage-6.gltf.

Critique: Cream stucco wall + tile roof now render; tower/marquee present but ornament schematic. Wall colour now encoded in stage-6 glTF (wall baseColorFactor present, verified in candidate.gltf; was texture-only in stage-5), lifting the prior materials cap except inferred 85002066.

Regression vs stage-5: primitive/vertex counts and bbox identical to stage-5 (geometry unchanged); only wall baseColorFactor added, so no new complexity, window-regularity or silhouette regression. X/bowtie pane triangulation noted in prior rounds persists where flagged. Evidence checked: cache-az8-8 nomination form/Section 7 text and photos where digitized, README palette/held_reason/stage-6 note, stage-6 glTF materials/geometry vs stage-5, and stage-6 renders (85002049/51/56/71 rendered front/back this round; geometry-identical models judged from stage-5 renders + verified identical geometry). Silhouette detail: signage lettering not modelled (panels/bands only); no statue-vs-spire confusion; dormers not documented and none added.
