---
nrhp_ref: 786999
name: Martin Hotel
state: nevada
county: humboldt
city: Winnemucca
address: 94 W. Railroad St.
gers_id: 5b86fbe4-b66b-4416-bd42-27447b63c8fe
overture_version: 2
status: finished
held_reason: null
lon: -117.73176018000001
lat: 40.97053734666667
eave_height_m: 3.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001067.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001067.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001067
anchor:
  lon: -117.73176018000001
  lat: 40.97053734666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000100000005d68531ad66e5dc03035f8b1387c444009810129d66e5dc072c8618b387c4440f319f5b5d36e5dc08b581f6a367c44406b0b7492d26e5dc09b5b7c65397c4440a699ee75d26e5dc05af624b0397c444005cd9d4fd36e5dc02a58e36c3a7c44403b110e07d36e5dc0b8f8252c3b7c4440996f33cbd46e5dc064f492b53c7c4440632bc313d56e5dc06a1327f73b7c44403f3b3b74d56e5dc08ee9094b3c7c4440fe90c888d56e5dc058045a153c7c4440fd59e2b7d76e5dc08d11e4fb3d7c44405c76887fd86e5dc0c41671f03b7c44405dad6e50d66e5dc08f09e7093a7c4440e0a293a5d66e5dc0e9f8c32a397c44405d68531ad66e5dc03035f8b1387c4440
  bbox:
  - -117.731964
  - 40.9704106
  - -117.7315955
  - 40.9706416
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001067 — Martin Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Martin Hotel (1880s dwelling, hotel 1913, rebuilt 1920), 94 W Railroad St, Winnemucca. Evidence: NPS Text Section 7 + Photos pp.1-3 viewed. Stucco vernacular commercial, complex plan: single-story front-gabled front section with bay along southeast half, cross-gable two-story hotel section behind (1908-12), single-story rear bunkroom extension, full-width front porch on six square posts over sidewalk with balustrade balcony above, stone foundation, composition shingle roofs, chimney. Separate neighbouring bar building NOT modelled.

## Match decision

Chosen 5b86fbe4 named 'Martin Hotel' (359 m2, 13.1 m, score 51.9, margin 20.9); rejected e31f3749 named Mineshaft Bar. Footprint extents 31.5x17.6 m in frame; model volumes within extents, flagged complex-plan approximation. Anchor unverified.
Anchor = footprint ring vertex-mean (-117.73176018000001, 40.97053734666667),
never the NRHP point [-117.73163883399997, 40.970695713000055]. Footprint 359.2 m2,
dist 13.1 m, score 51.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Martin Hotel. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 8.6 m. Eave 3.6 front / two-story ridge 8.6 m from Photos 1-2 proportion; Overture height 4.0 m rejected as single-story ML.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 03001067 Martin Hotel

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3.5/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Full-width front porch/balustrade balcony and southeast front bay are compressed to the model edge and barely read; cross-gable roof junctions are messy.
footprintProblem: none

## Assessment
Complex plan reads: single-story front section, two-story cross-gable hotel block, rear extension, stucco palette, chimney, regular rear/side windows. Named footprint 359 m2 converges.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Optional: deepen porch, make six posts/balcony rail and front bay explicit, clean roof valleys.
