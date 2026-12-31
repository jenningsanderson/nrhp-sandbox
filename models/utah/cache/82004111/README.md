---
nrhp_ref: 82004111
name: Gardner, James, House
state: utah
county: cache
city: Mendon
address: 173 North Main St.
gers_id: f23d296a-7407-4cd2-9e90-496feb18dda6
overture_version: 2
status: finished
held_reason: null
lon: -111.9767842
lat: 41.71062834
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004111.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004111.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004111
anchor:
  lon: -111.9767842
  lat: 41.71062834
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ace1c73d82fe5bc03fc0fffbf8da44408d4c1b6984fe5bc09ef64a0ff9da44406f055e7784fe5bc011be9c7ef5da44400f9e640685fe5bc0f97bce82f5da444074d99e0f85fe5bc078eba122f3da4440e139a5cd82fe5bc084f57f0ef3da4440527fbdc282fe5bc0c44e67ddf5da4440641b5d4a82fe5bc0dc9035d9f5da4440ace1c73d82fe5bc03fc0fffbf8da4440
  bbox:
  - -111.9768714
  - 41.7105425
  - -111.9766993
  - 41.7107257
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004111 — Gardner, James, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1870 2-story hall-and-parlor stone house (OCR-degraded Section 7), 1-story rear lean-to, symmetrical 3-bay facade facing east, gable-end fireplace chimneys, central wall gable with fishscale shingling, coursed composite sandstone walls ~16 in, plain frieze. Photo p.1 viewed (stone facade, central gable, 3 bays x2 stories). Front east per text.

## Match decision

Score 34.1, 5.9 m, margin 9.9; accepted (>=34 with margin, borderline).
Anchor = footprint ring vertex-mean (-111.9767842, 41.71062834),
never the NRHP point [-111.97680973499996, 41.710778308000044]. Footprint 220.9 m2,
dist 5.9 m, score 34.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.4 m. 2 stories scaled from photo; footprint includes rear lean-to.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# JUDGE — 82004111 Gardner, James, House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Score 34.1 at 5.9 m, borderline but accepted.

Final scores: 4/4/3/4/3 = 3.60
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: PASS
Largest discrepancy: Rear lean-to is a large blank volume; central fishscale wall gable undersized.
footprintProblem: none
Fix instructions: Detail lean-to openings, enlarge central gable/fishscale, gable-end chimneys.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.
