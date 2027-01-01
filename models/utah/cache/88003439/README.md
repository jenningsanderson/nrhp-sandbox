---
nrhp_ref: 88003439
name: Wellsville Relief Society Meeting House
state: utah
county: cache
city: Wellsville
address: 67 S. Center
gers_id: 28fb245d-a856-4c97-bfdc-2fab2d27e19b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.93469282
lat: 41.6378093
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003439.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003439.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003439
anchor:
  lon: -111.93469282
  lat: 41.6378093
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007144ad1fd1fb5bc05e5617a6a5d1444041fff3ead2fb5bc0229a8a9ea5d14440d0a2d2e3d2fb5bc04e3f4dd2a1d14440cb47f718d1fb5bc089fbd9d9a1d144407144ad1fd1fb5bc05e5617a6a5d14440
  bbox:
  - -111.9347484
  - 41.6377509
  - -111.9346373
  - 41.6378677
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88003439 — Wellsville Relief Society Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1875-77 Wellsville Relief Society Meetinghouse: one-story cross-wing/cruciform house, gable roofs, stuccoed walls (originally horizontal wood siding, stuccoed early 1900s), central gable section faces gable-end to street flanked by cross-wings 2-3 ft lower, concrete porch replacing wood, small enclosed rear porch, asphalt roof. Photo p.1 viewed (cruciform front, porch). Front taken west to Center St (inference).

## Match decision

Nearest 14.0 m, score 26.0 (<34), margin 23.3; 117 m2 fits small cross-wing, assumptive, identity_held.
Anchor = footprint ring vertex-mean (-111.93469282, 41.6378093),
never the NRHP point [-111.934766906, 41.63799190200007]. Footprint 116.7 m2,
dist 14.0 m, score 26.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.8 m, total 6.8 m. Central gable taller than wings per text (2-3 ft).
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Wing height offset made explicit (0.75 m), porch, windows all wing/central elevations, rear enclosed porch. Stucco vs siding: wall texture left as-is, unresolved in cache; identity unproven.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 88003439 Wellsville Relief Society Meeting House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held; stays HELD.

Final scores: 3/2/3/3/2 = 2.60
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: Identity unproven (14.0 m, score 26.0); cruciform wings read but openings sparse/blank sides, stucco vs siding unresolved.
footprintProblem: unsure-match
Fix instructions: Prove identity; wing height offset 2-3 ft, porch, side windows.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven (14.0 m, score 26.0); stucco vs original siding unresolved in cream texture, porch simplified.
footprintProblem: unsure-match
Regression check: No regression: cruciform wings with explicit height offset, regular windows all elevations, gable silhouette matches photo.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Form at bar but identity-held stays HELD, footprint <3.
