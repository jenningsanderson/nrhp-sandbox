---
nrhp_ref: 93001578
name: James, John P. and Sarah, House
state: utah
county: cache
city: Paradise
address: 210 W. 9000 South
gers_id: 9e28d888-af21-40c6-afac-8f3e06b26a24
overture_version: 2
status: finished
held_reason: null
lon: -111.83877313
lat: 41.56836487
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001578.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001578.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001578
anchor:
  lon: -111.83877313
  lat: 41.56836487
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001904560eadf55bc025c1655fc3c844407171f9b4aff55bc0fb41b85dc3c8444047f24bb3aff55bc0c3cb1d47bdc84440a19c0d9eaef55bc0588bf447bdc84440365ce49eaef55bc0213eb0e3bfc8444084447f0dadf55bc0b6fd86e4bfc844401904560eadf55bc025c1655fc3c84440
  bbox:
  - -111.8388493
  - 41.5682763
  - -111.8386873
  - 41.5684623
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001578 — James, John P. and Sarah, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1902 Neoclassical foursquare/box, substantial 2-story masonry on native stone foundation, main entry center north elevation onto substantial porch (reconstructed c.1945, columns + lathe balusters both levels, balcony under blind fishscale gable), paired windows, corner balcony. Photo p.1 viewed (brick foursquare, hip roof, porches). Front north per text. Small 23 m2 candidate is porch/outbuilding, rejected.

## Match decision

Score 35.3, 4.7 m, margin 0.9 over 23 m2 outbuilding candidate (rejected by size); accepted, margin explained.
Anchor = footprint ring vertex-mean (-111.83877313, 41.56836487),
never the NRHP point [-111.83889154399998, 41.568386334000024]. Footprint 206.6 m2,
dist 4.7 m, score 35.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 10.2 m. 2-story foursquare + hip from photo; Overture height 4.73 m ML below eave.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Corner balcony, blind fishscale gable disc, paired windows all elevations both floors, balusters both levels, dormers. Front-orientation inference retained.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 93001578 James, John P. and Sarah, House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Score 35.3 at 4.7 m, margin explained by rejected 23 m2 outbuilding; identity accepted, quality below bar.

Final scores: 4/3/3/4/3 = 3.40
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: HELD
Largest discrepancy: Corner balcony and blind fishscale gable missing; side/rear openings sparse for foursquare, porch levels crude.
footprintProblem: none
Fix instructions: Add corner balcony, fishscale gable, paired windows all elevations, balusters both levels.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/4/3.5/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Elongated footprint (13.5x20.6 m) makes foursquare read long and corner balcony/fishscale gable remain simplified; paired windows, dormers and two-level balusters now present.
footprintProblem: none
Regression check: No regression: paired regular windows all elevations, porch levels/balusters added, hip/dormer silhouette plausible, no floating features.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Meets bar; identity accepted score 35.3 with margin explained by rejected outbuilding.
