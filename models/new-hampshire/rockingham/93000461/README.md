---
nrhp_ref: 93000461
name: Fremont Meeting House
state: new-hampshire
county: rockingham
city: Fremont
address: 464 Main St.
gers_id: 7ed22f88-bdd7-4dfd-a82a-00a1e3243b31
overture_version: 2
status: finished
held_reason: null
lon: -71.12812579230769
lat: 42.98318470769231
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000461.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000461.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000461
sculpt: sculpt.py
anchor:
  lon: -71.12812579230769
  lat: 42.98318470769231
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000007bce273c32c851c0c16f438cd77d45402e1d739e31c851c05c7cc0f2d67d45408291973531c851c0d30847dad77d454040715bb631c851c0748a4457d87d45407c8ca83f31c851c0d807fe5cd97d4540fd61f0d533c851c0c50666e0db7d4540f7fd405e34c851c0a21c16b4da7d4540c731edf634c851c08a929048db7d4540c7bb236335c851c0d8497d59da7d4540a9bc1de134c851c00e49d2dad97d45409104865135c851c08b845be3d87d4540eccb88c132c851c0b0c2d265d67d45407bce273c32c851c0c16f438cd77d4540
  bbox:
  - -71.1282585
  - 42.9831054
  - -71.1280035
  - 42.9832726
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000461 — Fremont Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1800 twin-porch meeting house, 2-story frame gable, main 46ft6 x 36ft8, broad south facade central double door Greek Revival entablature, 2 windows each side 12/12, 5 gallery windows 12/8, east/west stair porches project ~11ft, 9ft5 deep, low half-hip roofs, south porch doors, end windows, attic 9/6, rear 4 windows/level, clapboard, asphalt, granite underpinning, brick chimney c.1840 behind ridge centre. Photo 1 south/east viewed.

## Match decision (confident)

Chosen GERS `7ed22f88-bdd7-4dfd-a82a-00a1e3243b31` v2, score 36.2, dist 3.8 m,
area 213.0 m². Top candidate score 36.2, dist 3.8m, 213.0m2; footprint 22.2x13.3m in frame vs documented main 46.5x36.7ft plus 11ft twin porches each end. Hearse house (1849) not in footprint, flagged not modelled.
Anchor = footprint ring vertex-mean (-71.12812579230769, 42.98318470769231), never the NRHP point
(-71.12830191199998, 42.983213128000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -30°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps and documented detail;
   lettering not modelled.

Heights eave 6.6 m / total 10.0 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 93000461 Fremont Meeting House
Judge agent: 8747b610-6435-4fc4-a684-32b6f9d18342
Scores: M/O/F/Mat/FP = 4/4/4/4/3 = 3.8
Final scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: Reconcile porch depth/placement and overall depth with the footprint (model 21.0x11.2m vs footprint frame 22.2x13.3m) without losing the documented 11ft x 9ft5in porch size.
footprintProblem: none
Main block 14.2x11.2m matches documented 46ft6in x 36ft8in; twin end stair porches with low hip roofs capture the rare twin-porch type in Photo 1.
South facade is correct: central double door with entablature, two windows each side below, five gallery windows above; rear four-per-level and attic gable windows present.
Window rhythm is regular with no regression; porch south doors and outer landing windows are placed as described.
White clapboard, dark asphalt, granite underpinning band and single brick chimney behind ridge centre are all present, though chimney accent colour is blue-grey rather than brick.
Footprint fit is the weak point: confident match (3.8m) but model underfills footprint depth, mainly around the centred porches.
