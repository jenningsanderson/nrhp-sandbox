---
nrhp_ref: 82004109
name: Hanson, Soren, House
state: utah
county: cache
city: Hyrum
address: 166 W. Main St.
gers_id: 9845b4fd-7e4d-404c-9b32-b1fb0dfe91b7
overture_version: 2
status: finished
held_reason: null
lon: -111.85987068
lat: 41.63441173
eave_height_m: 7.2
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004109.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004109.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004109
anchor:
  lon: -111.85987068
  lat: 41.63441173
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f17e81c506f75bc0576b724232d14440f16778b306f75bc0f684db9035d14440261c7a8b07f75bc0853fc39b35d144401afb928d07f75bc080b09d3935d144408a7cf20b0af75bc06ea1d05735d1444060144e1c0af75bc0d4168d6b32d14440f17e81c506f75bc0576b724232d14440
  bbox:
  - -111.8599921
  - 41.6343463
  - -111.859784
  - 41.6344485
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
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

# 82004109 — Hanson, Soren, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Soren Hanson 'castle' 1905-07, 2.5-story Queen Anne brick, stone foundation, hipped core, gabled bays, circular SE tower with 20-ft peak, 3 wrap windows/story on tower, 5 dormers, main bay 4 windows + balcony with wrought-iron balustrade, segmental arch with SH keystone, wrap porch on 12 composite columns, 3 chimneys (east ornate). Photo p.1 viewed (tower left, porch, gables). Front taken south, tower SE per text.

## Match decision

Score 35.0, 5.0 m, margin 16.9; accepted (>=34 with margin).
Anchor = footprint ring vertex-mean (-111.85987068, 41.63441173),
never the NRHP point [-111.86003641199994, 41.63434214600005]. Footprint 172.9 m2,
dist 5.0 m, score 35.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.2 m, total 15.5 m. Tower peak 20 ft above tower windows per text; total scaled from photo.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Tower wrap windows 3/story x3 levels, 5 full-scale dormers, main-bay balcony+balustrade, arched main-bay windows (keystone), porch column rhythm, side/rear windows both floors, trim band thinned to wall material.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 82004109 Hanson, Soren, House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Score 35.0 at 5.0 m; identity accepted, quality below bar.

Final scores: 4/3/3/4/3 = 3.40
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: HELD
Largest discrepancy: Circular tower is a blank cylinder: no 3 wrap windows/story; 5 dormers and main-bay balcony/keystone weak or missing.
footprintProblem: none
Fix instructions: Add tower wrap windows both stories, 5 dormers, balcony balustrade, SH keystone arch, porch column rhythm.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 4/4/3.5/4/3 = 3.70
Verdict: PASS
Largest discrepancy: Dormer/keystone detail still simplified and tower wrap windows read as dark slots, but 3/story tower windows, 5 dormers, balcony and porch rhythm are present.
footprintProblem: none
Regression check: No regression: regular arched/rectangular openings, tower/dormer silhouette matches photo, no floating features.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Meets bar; identity accepted at score 35.0/5.0 m.
