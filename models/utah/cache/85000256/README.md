---
nrhp_ref: 85000256
name: Richmond Tithing Office
state: utah
county: cache
city: Richmond
address: 31 S. State St.
gers_id: 0faff25f-103a-4c38-bc7b-b94aa2bb912b
overture_version: 2
status: finished
held_reason: null
lon: -111.80834619
lat: 41.92209868
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000256.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000256.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000256
anchor:
  lon: -111.80834619
  lat: 41.92209868
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b99f9d1dbaf35bc0ce4f166305f64440a146c60fbaf35bc0ef75ad1809f64440d5f48f74bcf35bc0e36bcf2c09f6444029f3ea77bcf35bc025ebcb2d08f64440b7f2edb8bcf35bc0e429503008f64440c92fcdbebcf35bc0d9f7979306f644404651b17bbcf35bc0af78ea9106f644402e0fe37fbcf35bc02d86617605f64440b99f9d1dbaf35bc0ce4f166305f64440
  bbox:
  - -111.8083951
  - 41.9220394
  - -111.8082313
  - 41.922155
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 85000256 — Richmond Tithing Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1907 one-story square red-brick tithing office type No.3, pyramid roof, coursed ashlar foundation, projecting gabled facade pavilion with flat-arch opening, inset panel, semicircular vent, corner pilasters, 2 angled doors under pavilion, pairs of 1-over-1 sash flanking, wide brick frieze/string courses, rock-faced relieving arches, small domed cupola. Photo p.1 viewed (pavilion, cupola, paired windows). Facade taken west to State St (inference).

## Match decision

Score 39.6, 0.4 m, margin 17.3; accepted.
Anchor = footprint ring vertex-mean (-111.80834619, 41.92209868),
never the NRHP point [-111.80829346599995, 41.92203704600007]. Footprint 158.3 m2,
dist 0.4 m, score 39.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 8.4 m. Pyramid roof + cupola from photo; Overture height 4.56 m ML near eave.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# JUDGE — 85000256 Richmond Tithing Office (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Score 39.6 at 0.4 m; identity accepted.

Final scores: 4/4/4/4/4 = 4.00
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: PASS
Largest discrepancy: Cupola small and chimney oversized; corner pilasters/frieze simplified, but pavilion, paired sash, pyramid roof read clearly.
footprintProblem: none
Fix instructions: Enlarge domed cupola, shrink chimney, add pilasters/string courses.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.
