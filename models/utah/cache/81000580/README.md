---
nrhp_ref: 81000580
name: Smithfield Public Library
state: utah
county: cache
city: Smithfield
address: 25 N. Main St.
gers_id: d61197d5-0639-4583-b389-99d9ebf35c2a
overture_version: 1
status: finished
held_reason: null
lon: -111.82103336
lat: 41.83701972
eave_height_m: 5.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000580.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000580.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000580
anchor:
  lon: -111.82103336
  lat: 41.83701972
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000540a70308af45bc0e6da615d26eb4440e2314d228cf45bc063586a6226eb444041518f238cf45bc08834852925eb4440ee2186c28cf45bc0b1b3322b25eb444076c075c58cf45bc0e257ace122eb4440ee5234208cf45bc0b9d8fedf22eb4440d61066248cf45bc06d8fde701feb4440efe53e398af45bc0f011d66b1feb4440540a70308af45bc0e6da615d26eb4440
  bbox:
  - -111.821092
  - 41.8368964
  - -111.8209344
  - 41.8371089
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

# 81000580 — Smithfield Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Prairie Style one-story brick library, raised basement, flat roof, projecting central entrance bay, massive piers framing entrance, smaller piers dividing leaded-glass window bands, projecting concrete sills/coping, symmetrical facade, single rear chimney. Photo p.1 viewed (front+side, stairs to raised entrance). Facade taken as east to Main St (inference from footprint long axis N-S).

## Match decision

Point-in-footprint, score 90.0, margin 60.4; accepted.
Anchor = footprint ring vertex-mean (-111.82103336, 41.83701972),
never the NRHP point [-111.82095358099997, 41.83710368800007]. Footprint 253.3 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.6 m, total 6.4 m. Raised basement + one story scaled from photo vs 23.5 m depth; flat roof kept flat with parapet coping.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# JUDGE — 81000580 Smithfield Public Library (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Point-in-footprint score 90; identity accepted.

Final scores: 4/3/3/4/4 = 3.60
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: PASS
Largest discrepancy: Prairie piers/leaded window bands and raised-basement stairs are simplified to regular windows; projecting central bay weak.
footprintProblem: none
Fix instructions: Deepen central bay, add massive piers + leaded bands, raised basement/stair walls, coping.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.
