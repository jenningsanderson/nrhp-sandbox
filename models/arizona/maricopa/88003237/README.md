---
nrhp_ref: '88003237'
name: Maricopa County Courthouse
state: arizona
county: maricopa
city: Phoenix
address: 125 W. Washington St.
gers_id: 18cde516-fb9a-4802-9bff-e4d2f22085c7
overture_version: 2
status: held
held_reason: identity_held name/address convergence
lon: -112.07581931
lat: 33.44774965
eave_height_m: 24.0
total_height_m: 27.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003237.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003237.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003237
sculpt: sculpt.py
anchor:
  lon: -112.07581931
  lat: 33.44774965
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000250000003649e29bdc045cc02d7189c855b94040f3c3ad27df045cc057f036ca55b94040bd231928df045cc05efb5d3354b94040768bc058df045cc05efb5d3354b94040768bc058df045cc05445a79d50b940400bd5cdc5df045cc05445a79d50b940400bd5cdc5df045cc01f7a9cb34fb94040d53439c6df045cc04f8ea78a4eb94040768bc058df045cc04f8ea78a4eb9404040eb2b59df045cc0d4c0ea234bb940402f69311ddf045cc0d4c0ea234bb940402f69311ddf045cc0453a4db049b94040c328081edf045cc0be761f3647b94040426ac999dc045cc094f7713447b940408f4c2c95dc045cc0453a4db049b940408f4c2c95dc045cc0eb724a404cb94040ef2c8bd3da045cc02c34c63d4cb940408be07f2bd9045cc02c34c63d4cb9404092bd9470d7045cc02c34c63d4cb940408d79c2b7d5045cc09874ef3c4cb940408d79c2b7d5045cc0c2b755b549b94040a07a5a34d3045cc0c2b755b549b94040a07a5a34d3045cc08c2892544bb940405353dc02d3045cc08c2892544bb9404088f37002d3045cc08ae8d7d64fb9404088f37002d3045cc0c364aa6054b940406adac534d3045cc0c364aa6054b940406adac534d3045cc02167abdc55b940402d7189c8d5045cc0b62682dd55b94040f8d0f4c8d5045cc0f9ed354e54b940407fab2b55d8045cc0f9ed354e54b940407fab2b55d8045cc0933c32b154b940404f3bfc35d9045cc0933c32b154b94040370d9b12da045cc0933c32b154b94040370d9b12da045cc0f3e8465854b9404000a94d9cdc045cc087a81d5954b940403649e29bdc045cc02d7189c855b94040
  bbox:
  - -112.0761581
  - 33.4474855
  - -112.075379
  - 33.4479329
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: identity_held name/address convergence
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88003237 — Maricopa County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix), `stage-6.gltf` (round-2 fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1929 Maricopa County Courthouse/Phoenix City Hall: approx 130x230ft, six-story central block seven bays, projecting four-story three-bay east/west wings linked by single-bay connectors, poured concrete with terra-cotta panels, clay tile roof, steel casement windows in tall arched bays upper floors, arched formal entrances. Photos 1-3 viewed.

## Match decision

Chosen GERS `18cde516-fb9a-4802-9bff-e4d2f22085c7` v2, score 25.7, dist 14.3 m,
area 2456.5 m², sources OpenStreetMap, USGS Lidar.
nearest candidate 14.3m named Historic City Hall (same combined city-county building), score 25.7; identity_held assumptive by address/name/size convergence, footprint is the documented 70x40m block. Anchor = footprint ring vertex-mean (-112.075819, 33.447750),
never the NRHP point (-112.07553241, 33.44806260300004).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): hip roofs removed: symmetrical flat parapeted centre and equal four-story three-bay wings about u=6, low clay-tile caps inset behind parapet bands, terra-cotta pier strips between south bays. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

6. Round-2 fix (stage-6, re-judge 3.40, features 3): fenestration hierarchy restored —
centre seven bays as tall two-story arched casements (2.3 m wide, 5.0–13.9 m, with
mullion/transom bars), wings narrower 1.7 m two-story arches under an archivolt band,
side elevations 1.6 m, tower rows distinct above a stringcourse; raised piers with
terra-cotta console brackets between every centre/wing bay on both fronts, centre
piers projecting above the roofline with console caps; stepped cornice/parapet caps,
terra-cotta coping blocks at regular intervals on the flat wing parapets (inset pale
wing roofs, no flat red caps); documented low hipped clay-tile roof inset behind the
centre parapet; arched formal portals on both fronts (3.4 m arch, flanking piers,
entablature, grille bars, widened steps). Wall colour encoded via
`write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)`.

Wall [0.78, 0.68, 0.55, 1] texture `ashlar`, roof [0.6, 0.3, 0.2, 1], accent dark glass
only. Heights eave 24.0 m / total 27.0 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 88003237 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3/3.5/2.5/2.5/3 = 2.90
Verdict: HELD
Largest discrepancy: large hip roofs and asymmetric wing ranges replace the symmetrical parapeted six-story block with four-story three-bay wings in photos
footprintProblem: none

## Critique
130x230 ft concrete/terra-cotta courthouse, seven-bay centre, arched tall bays. Many regular arched opening rows are good, but ranges are asymmetric (-31..-13.5 vs 25.5..40.5) and hip caps dominate silhouette vs low clay-tile/parapet in photos. Identity by Historic City Hall name/size convergence only. Wall baseColorFactor absent, ashlar tan palette lost to pale texture.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 4/3.5/3/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: inset clay-tile roof slabs read as flat red caps and tall arched casement bays are reduced to small slit openings
footprintProblem: none

Stage-5 is a real massing fix vs stage-3: hip roofs removed, symmetrical parapeted six-story centre with equal four-story three-bay wings, terra-cotta pier strips, wall factor [0.78,0.68,0.55] ashlar tan encoded. Silhouette now matches Section 7/photos, but window scale/arching and roof-cap treatment keep features below pass; identity rests on name/size convergence.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.

## Re-judge (stage-6)
Evidence: cache-az8-11 Section 7/desc + Photos sheet, stage-6 render vs stage-5 render and photos, candidate.gltf == rounds/stage-6.gltf (md5-verified, no rebuild), wall baseColorFactor [0.78,0.68,0.55] encoded with ashlar texture, roof [0.6,0.3,0.2]. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity cap applied.
Final scores: 4/4/3.5/3.5/3 = 3.60
Verdict: PASS
Largest discrepancy: identity still assumptive by Historic City Hall name/address/size convergence and modelled depth underfills the H-plan footprint; centre hip reads as a broad red slab and variegated terra-cotta paneling / honeycomb jail infill are not differentiated
footprintProblem: none

Stage-6 fixes the stage-5 hold: centre seven bays and wing three bays are again tall two-story arched casements with mullion/transom bars (not slits), raised piers with terra-cotta console brackets separate every bay and project above the centre roofline, flat wing roofs are pale inset slabs with terra-cotta coping blocks at regular intervals (flat red caps gone), low hipped clay-tile roof sits inset behind the centre parapet, and arched formal portals with flanking piers/entablature/grille appear on both fronts — all matching Section 7 and Photos 1-3 (six-story centre, four-story wings, stringcourses, archivolt wing bays). Palette from materials is encoded, not just in README.
Regression/detail: no regression vs stage-5 — openings remain regular repeated arches with consistent widths/heights, no door/window overlap, no invented signage lettering, chimneys or dormers; silhouette details (piers/consoles above roofline, coping blocks, portal arches) are documented, not generic complexity. Coping/console blocks read dotty at render scale but follow the documented regular-interval articulation.
