---
nrhp_ref: 85000800
name: Home Economics/Commons Building
state: utah
county: cache
city: Logan
address: Off US 89, Utah State University
gers_id: 1bcf6344-4adb-47d9-9a6f-37b5ddffc16a
overture_version: 4
status: finished
held_reason: null
lon: -111.81210438
lat: 41.73997566
eave_height_m: 8.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000800.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000800.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000800
anchor:
  lon: -111.81210438
  lat: 41.73997566
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002500000012b644d3fef35bc0c405a051bade44401e1c4707fff35bc0c405a051bade444048e00f3ffff35bc0c405a051bade4440ca76741200f45bc059c57652bade44406b57321100f45bc084921337b8de4440f43dd983fff35bc0efd23c36b8de444007f41d57fef35bc05a136635b8de4440a8c06e7dfdf35bc0c5538f34b8de4440c61e3581fdf35bc0a5677a89b1de44406e4100baf9f35bc028ea7184b1de44400f22beb8f9f35bc07539ca66b3de44404b299e69f8f35bc04bba1c65b3de4440c3459330f8f35bc04bba1c65b3de44408da5fe30f8f35bc0046a7b05b3de44407b2304f5f7f35bc00a4158d7b2de4440cf97288cf7f35bc01c5025b9b2de4440bdd0121af7f35bc0c27aede3b2de44404641f0f8f6f35bc057f20c75b3de4440f90269b5f6f35bc057f20c75b3de44406b93d453f5f35bc057f20c75b3de44406b93d453f5f35bc04a10093ab5de4440bec2ddb4f4f35bc04a10093ab5de4440b99278d4f3f35bc0b5503239b5de4440ee320dd4f3f35bc0fcb44071b6de44407187f2aaf3f35bc0fcb44071b6de44401268b0a9f3f35bc064254113bcde4440c4680c29f5f35bc0f9e41714bcde4440ff80bd78f5f35bc0f9e41714bcde44401736b9cef5f35bc0f9e41714bcde44401b2c9ca4f9f35bc02364c515bcde44401b2c9ca4f9f35bc0d5f48f74bcde4440039f7afffaf35bc0ff733d76bcde4440cdcd37a2fbf35bc094331477bcde444055247035fcf35bc029f3ea77bcde4440de770c8ffdf35bc0bdb2c178bcde44407237e38ffdf35bc09b86f24fbade444012b644d3fef35bc0c405a051bade4440
  bbox:
  - -111.8125044
  - 41.7397924
  - -111.811747
  - 41.7401267
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000800 — Home Economics/Commons Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1935 Home Economics/Commons, USU: large 2-story flat-roofed Art Deco brick building, rectangular plan, entrance off-center on slightly projecting bay, rhythmic narrow recessed window panels, crenelated parapet, corbelled brick mullions with geometric capitals, stainless doors, zigzag transom tracery, corbelled stepped columns, greenhouse addition at one end (not modelled separately). Photo p.1 viewed (long crenelated facade). Facade taken south (inference).

## Match decision

Point-in-footprint named 'Family Life (FL)' (renamed), score 90.0; accepted.
Anchor = footprint ring vertex-mean (-111.81210438, 41.73997566),
never the NRHP point [-111.81201963799998, 41.74007310500008]. Footprint 1655.2 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Family Life (FL). Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 9.6 m. 2 tall stories + crenelated parapet; Overture height 9.01 m ML supports total.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Crenelated parapet merlons, pier/capital recessed window panels enlarged, stepped entrance bay with zigzag transom band, greenhouse addition east end, side/rear rhythm, beige band to wall.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 85000800 Home Economics/Commons Building (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Point-in-footprint named 'Family Life (FL)' (renamed); identity accepted.

Final scores: 4/3/2/3/4 = 3.20
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: HELD
Largest discrepancy: Art Deco crenelated parapet, corbelled mullions/columns, zigzag transom and greenhouse addition missing; windows too small/narrow.
footprintProblem: none
Fix instructions: Add crenellation, recessed window panels with capitals, stepped entrance bay, greenhouse.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Greenhouse addition reads as dark box and zigzag transom/capitals are simplified bands, but crenelated parapet, recessed panels and stepped entrance now present.
footprintProblem: none
Regression check: No regression: regular narrow window panels, flat roof flat, crenellation silhouette matches photo.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Meets bar; point-in named footprint identity accepted.
