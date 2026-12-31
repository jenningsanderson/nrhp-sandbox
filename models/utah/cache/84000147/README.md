---
nrhp_ref: 84000147
name: Richmond Carnegie Library
state: utah
county: cache
city: Richmond
address: 6 W. Main St.
gers_id: 6998eded-6ca5-4dbc-9575-b0afbaea6eec
overture_version: 2
status: finished
held_reason: null
lon: -111.80974025
lat: 41.92289676
eave_height_m: 6.0
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000147.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000147.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000147
anchor:
  lon: -111.80974025
  lat: 41.92289676
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000dde396a0d0f35bc0263f3d111ff6444089e53b9dd0f35bc0606523c621f6444005a22765d2f35bc0482355ca21f64440dc227a63d2f35bc024754c2723f64440a032a3c4d3f35bc07773a72a23f64440c9b150c6d3f35bc04e5656e421f64440bd48b258d4f35bc078d503e621f6444010470d5cd4f35bc0203a4e1b1ff64440dde396a0d0f35bc0263f3d111ff64440
  bbox:
  - -111.8098364
  - 41.9228231
  - -111.8096078
  - 41.9229482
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

# 84000147 — Richmond Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1913-14 Carnegie library, one-story yellow brick, raised basement, flat roof, Classical Revival: symmetrical 5-bay facade, pilasters with geometric capitals dividing bays, center projecting entrance pavilion framed by brick piers with small red-brick-banded windows, large 3-pane window bays with 3-pane transoms, wide cornice + parapet. Photo p.1 viewed (corner, pilasters, raised entry). Facade taken south to Main St (inference).

## Match decision

Named candidate 'Richmond City Library', score 58.2, 2.5 m, margin 45.2; accepted. Note same GERS appears as distant candidate for 85000256/86000731, rejected there.
Anchor = footprint ring vertex-mean (-111.80974025, 41.92289676),
never the NRHP point [-111.80963133199998, 41.92292828200004]. Footprint 205.1 m2,
dist 2.5 m, score 58.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Richmond City Library. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.0 m, total 6.9 m. Raised basement + one story from photo; flat roof kept flat.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# JUDGE — 84000147 Richmond Carnegie Library (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Exact-name 'Richmond City Library' candidate; identity accepted.

Final scores: 4/3/3/4/4 = 3.60
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: PASS
Largest discrepancy: Pilasters with geometric capitals and red-brick-banded pavilion windows weak; 3-pane transoms simplified.
footprintProblem: none
Fix instructions: Strengthen pilasters/capitals, pavilion piers, transom bands, parapet cornice.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.
