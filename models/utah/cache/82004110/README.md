---
nrhp_ref: 82004110
name: Smith, William McNeil, House
state: utah
county: cache
city: Logan
address: 116 S. 100 East
gers_id: 71dd4ab3-c38c-4926-8730-e5784a29ed55
overture_version: 1
status: finished
held_reason: null
lon: -111.8320335
lat: 41.72891442
eave_height_m: 5.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004110
anchor:
  lon: -111.8320335
  lat: 41.72891442
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002dc1f39c3ef55bc0ba2af5d14edd4440cd391d6d41f55bc031a30ee14edd44406715ec7541f55bc0392a37514bdd4440c89cc2a53ef55bc02df246414bdd44402dc1f39c3ef55bc0ba2af5d14edd4440
  bbox:
  - -111.8321204
  - 41.7288591
  - -111.8319466
  - 41.7289697
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004110 — Smith, William McNeil, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1.5-story shiplap frame Eastlake box, wood-shingle gable roof, rock foundation, 4 corbelled chimneys, cross gables N/W/S capping 2nd-story bays with fan stickwork, fishscale shingles, zigzag fringe, elaborate 1-story Eastlake porch across facade with balustrade/newels, pedimented porch roof. Photo p.1 viewed (facade porch, cross gable, balcony rail). Front taken west to 100 East (inference: address east side street).

## Match decision

Score 38.9, 1.1 m, margin 8.2; accepted.
Anchor = footprint ring vertex-mean (-111.8320335, 41.72891442),
never the NRHP point [-111.83207811999995, 41.728851020000036]. Footprint 171.5 m2,
dist 1.1 m, score 38.9, sources ['OpenStreetMap'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.4 m, total 8.6 m. 1.5 stories scaled from photo vs 14.4x12.2 m footprint.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# JUDGE — 82004110 Smith, William McNeil, House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Score 38.9 at 1.1 m; identity accepted.

Final scores: 4/3/3/4/4 = 3.60
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: PASS
Largest discrepancy: Eastlake stickwork/fishscale/zigzag fringe and cross-gable bays simplified; side elevations sparse.
footprintProblem: none
Fix instructions: Add fan stickwork, fishscale gables, porch balustrade/newels, regular side windows.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.
