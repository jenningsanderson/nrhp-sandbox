---
nrhp_ref: 97000261
name: Bankhead, Heber K. and Rachel H., House
state: utah
county: cache
city: Wellsville
address: 185 E 800 South
gers_id: 7d07a832-134d-47d1-83fd-7dc78582112c
overture_version: 2
status: finished
held_reason: null
lon: -111.93037105
lat: 41.62221598
eave_height_m: 5.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000261
anchor:
  lon: -111.93037105
  lat: 41.62221598
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000dbaced089fb5bc046cc913aa6cf44407764517d8cfb5bc040f5b468a6cf444088b839958cfb5bc06b80d250a3cf44401f0eb7e889fb5bc006178623a3cf44400dbaced089fb5bc046cc913aa6cf4440
  bbox:
  - -111.9304555
  - 41.6221661
  - -111.9302866
  - 41.6222659
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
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

# 97000261 — Bankhead, Heber K. and Rachel H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1897 1.5-story red-brick central-block-with-projecting-bays Victorian/Queen Anne house, concrete-covered stone foundation, 3-course brick water table, 2 main facades (south+east) each with decorative porch (scrollwork, brackets, lathe columns), fishscale gables, carved bargeboards/pendants, dentiled window heads, south gable fixed window+transom with stone lintel, east gable fixed+flanked sash with keystone hoodmolding, pair above. Photo p.1 viewed (brick mass, porches, gables).

## Match decision

NRHP point displaced ~55 m north: nearest candidates 43.5/50.1 m score 0. Reassigned to house-class 142 m2 footprint whose centroid is ~7 m from secondary published coords 41.62222,-111.93028 (Wikipedia, from NRHP), size/form convergence; 49 m2 shed-like candidate rejected.
Anchor = footprint ring vertex-mean (-111.93037105, 41.62221598),
never the NRHP point [-111.93034488799998, 41.62271588400006]. Footprint 141.9 m2,
dist 50.1 m, score 0.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 9.0 m. 1.5 stories + steep gables from photo.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Both porches with brackets/columns, fishscale gable discs, dentiled-head band, water table, windows reduced to documented scale, side/rear rhythm.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 97000261 Bankhead, Heber K. and Rachel H., House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Secondary-coords reassignment PROVEN as published: 41.62222,-111.93028 (arc-second precision) ~7 m from footprint centroid, 142 m2 house vs rejected 49 m2 shed; identity accepted, quality below bar.

Final scores: 4/3/3/4/3 = 3.40
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: HELD
Largest discrepancy: Two decorative porches/fishscale gables/bargeboards simplified; windows oversized, dentiled heads/hoodmolding missing.
footprintProblem: none
Fix instructions: Scrollwork/brackets/lathe columns both porches, fishscale gables, dentiled heads.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 4/3.5/4/4/3 = 3.70
Verdict: PASS
Largest discrepancy: Scrollwork/bargeboards/dentiled heads simplified to bands/discs and windows still tall, but both porches, fishscale gables, water table now read. Identity PROVEN explicitly: README secondary published coords 41.62222,-111.93028 are ~7 m from footprint anchor -111.93037105,41.62221598, 142 m2 house vs rejected 49 m2 shed (coords not in cache Text, proof is as-published in README/initial judge).
footprintProblem: none
Regression check: No regression: regular windows reduced toward documented scale, porch/gable silhouette matches photo, no floating features.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Meets bar; identity proven as published, footprint fits.
