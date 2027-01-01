---
nrhp_ref: 83004418
name: Willie, James G., House
state: utah
county: cache
city: Mendon
address: 97 N. 100 West
gers_id: e37bd3b8-09e9-45f4-a8a6-eef7a1a7f3dc
overture_version: 2
status: finished
held_reason: null
lon: -111.97953844
lat: 41.70978074
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004418
anchor:
  lon: -111.97953844
  lat: 41.70978074
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c4133070affe5bc0c7fe68eed7da44409a7d795caffe5bc0a18ca7d4dbda4440b274f4aeb0fe5bc01805c1e3dbda44403a13e4b1b0fe5bc090977f3edbda444099d0c9f7b1fe5bc07250c24cdbda4440c96b6f01b2fe5bc0f64ebb4ed9da4440a09339f1b0fe5bc0d2d4fc42d9da44404690eff7b0fe5bc068f62fffd7da4440c4133070affe5bc0c7fe68eed7da4440
  bbox:
  - -111.9796146
  - 41.7097147
  - -111.9794532
  - 41.7098355
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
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

# 83004418 — Willie, James G., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1865-67 1.5-story central-hall coursed-rubble stone house, plain 5-bay facade facing east, ashlar quoins, Greek Revival pedimented porch, molded entablature, cornice returns, 2 gable-end chimneys, 1950s rear addition, stone painted green 1950s (modelled stone tone, paint noted). Photo p.1 viewed (5-bay facade, pediment porch, chimneys).

## Match decision

Score 35.2, 4.8 m, margin 4.1 over 8.9 m candidate; accepted (>=34), margin small noted.
Anchor = footprint ring vertex-mean (-111.97953844, 41.70978074),
never the NRHP point [-111.97955763099998, 41.70967408400003]. Footprint 136.2 m2,
dist 4.8 m, score 35.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 7.2 m. 1.5 stories scaled from photo.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Rear addition detailed all sides, centred full-scale pediment porch, 5-bay + half-storey rhythm, cornice returns. Green-painted stone: wall colour left stone tone, paint noted in README (palette limit).

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 83004418 Willie, James G., House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Score 35.2, margin 4.1; identity accepted, quality below bar.

Final scores: 4/4/3/3/3 = 3.40
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: HELD
Largest discrepancy: 1950s rear addition is blank slab; pedimented porch skewed/small; green-painted stone not clearly conveyed.
footprintProblem: none
Fix instructions: Detail rear addition openings, centre pediment porch, note/paint stone tone.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Green-painted stone only hinted by greenish-grey texture mean (146,147,126); rear addition openings are generic rhythm.
footprintProblem: none
Regression check: No regression: 5-bay + half-storey rhythm regular, centred pediment porch, cornice returns, chimneys in silhouette.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Meets bar; identity accepted score 35.2.
