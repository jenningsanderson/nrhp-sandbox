---
nrhp_ref: 97000225
name: Olson, Erick Lehi and Ingrid Larsen, House
state: utah
county: cache
city: River Heights
address: 490 East 600 South
gers_id: b85634b5-875b-450c-beb9-a5fcf3b39fcd
overture_version: 2
status: finished
held_reason: null
lon: -111.82269797
lat: 41.72161892
eave_height_m: 3.9
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000225.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000225.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000225
anchor:
  lon: -111.82269797
  lat: 41.72161892
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ce22cacda6f45bc0076f59cf5adc444046a11b50a5f45bc0dbdd03745fdc444093c2610ea7f45bc05dfe9eb360dc4440c83148b0a7f45bc05e7aa0ba5edc4440e017f263a7f45bc094d519845edc4440332aba3fa8f45bc02a2b97d75bdc4440ce22cacda6f45bc0076f59cf5adc4440
  bbox:
  - -111.8227691
  - 41.7215213
  - -111.8225899
  - 41.7217011
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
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

# 97000225 — Olson, Erick Lehi and Ingrid Larsen, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1891-92/1903 one-story Victorian eclectic wood-frame house facing north, stone foundation, drop/novelty siding, front portion 1903 with 2 front-facing gables, bay window in east gable, large front windows with leaded transoms, picture window side bay, cornerblock bulls-eye window frames, asphalt roof, porch across front (bargeboards removed); rear summer kitchen/laundry via breezeway is second building, not modelled. Photo p.1 viewed (twin front gables, porch).

## Match decision

Score 35.4, 4.6 m, margin 26.6; accepted (house only).
Anchor = footprint ring vertex-mean (-111.82269797, 41.72161892),
never the NRHP point [-111.82260860699995, 41.72171371300004]. Footprint 153.5 m2,
dist 4.6 m, score 35.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.9 m, total 6.8 m. One story + front gables from photo.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Full front porch, east-gable bay prism, leaded transom bands, bulls-eye gable discs, side picture window, rear/side rhythm. Rear breezeway building not modelled (documented separate).

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 97000225 Olson, Erick Lehi and Ingrid Larsen, House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Score 35.4 at 4.6 m; identity accepted, quality below bar.

Final scores: 3/3/3/4/3 = 3.20
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: HELD
Largest discrepancy: Twin front gables read but porch across front and east bay/picture windows weak; sides blank, rear breezeway building ambiguity.
footprintProblem: none
Fix instructions: Full front porch, bay window in east gable, leaded transoms, side picture window.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: Twin front gables/porch/east bay read, but leaded transoms/bulls-eye discs simplified and elongated footprint depth remains approximate; rear breezeway building correctly excluded.
footprintProblem: none
Regression check: No regression: regular side/rear rhythm, picture window added, gable/porch silhouette matches photo.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Meets bar exactly; identity accepted score 35.4/4.6 m.
