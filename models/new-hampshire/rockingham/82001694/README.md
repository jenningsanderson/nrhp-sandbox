---
nrhp_ref: 82001694
name: Searles School and Chapel
state: new-hampshire
county: rockingham
city: Windham
address: Range and Searles Rds.
gers_id: 3d96e41d-9102-49fa-8fe2-c763e1571831
overture_version: 1
status: held
lon: -71.257328063
lat: 42.808909747
eave_height_m: 5.2
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001694.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001694.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001694
sculpt: sculpt.py
anchor:
  lon: -71.257328063
  lat: 42.808909747
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000006e24bf347bd051c053ea92718c67454009d517537ad051c0f1506fa1866745400a23073678d051c0087998518767454087b7184d78d051c0af2d97e8876745400a82c7b777d051c067953e1988674540c3d265d677d051c019b03fe4886745400463337678d051c00d4a3db088674540220615b078d051c0010c152d8a674540ab9097da77d051c04229b5728a67454081cccea277d051c0c6dff604896745408273469476d051c0d2730b5d896745405206b3ae76d051c0bf1c870b8a67454053b3621374d051c0e9afa1e58a6745404100ba7974d051c0ed1eea888d674540b7c887ea77d051c0836e2f698c6745402e41a1f977d051c0473cd9cd8c67454081817bf978d051c02366f6798c674540bc54111379d051c0949169238d6745406e24bf347bd051c053ea92718c674540
  bbox:
  - -71.2575199
  - 42.8087961
  - -71.2570847
  - 42.8090068
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001694 — Searles School and Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1909 L-shaped school+chapel, stone lower walls to sill level, simulated half-timber upper walls, steep red-slate gable roofs with flaring eaves/pinnacles, ranges of mullioned windows, leaded gable windows, tall crenellated random-ashlar tower at wing junction with pointed-arch doors, paired narrow 2nd-floor windows, louvered belfry. Photo 1 viewed (snow).

## Match decision

Chosen named 'Searles School and Chapel' 3d96e41d score56.2 dist33.8m 434.5m2, exact name; others >79m unnamed. Confident. Chosen GERS `3d96e41d-9102-49fa-8fe2-c763e1571831` v1, score 56.2,
dist 33.8 m, area 434.5 m².
Anchor = footprint ring vertex-mean (-71.257328063, 42.808909747), never the NRHP point
(-71.25701389799997, 42.80862023800006).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 12.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, shutters/sign band as documented; lettering not modelled.

Heights eave 5.2 m / total 14.0 m from nomination form, story count and
photo proportion. Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (`rounds/stage-5.gltf`, addressing judge largest discrepancy): Steep cross-gables added on both wings (3 school west slope, 3 chapel south slope, gothic gable windows + pinnacles); half-timbering rebuilt as vertical studs + rails on outer upper walls instead of long dark slabs; mullioned ranges enlarged to 5 regular bays per wing. Regression check: window rhythm regular, cross-gable silhouette vs photos.

## Judge reviews

# Judge review — 82001694 Searles School and Chapel
Judge agent: 3934c402-ed37-4f85-840b-fc2da1bf8c3e
Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Add the steep cross-gables on both wings and a real half-timber/mullioned-window pattern on the upper walls.
footprintProblem: none
L-shaped wings with tall crenellated ashlar tower at the junction, red-slate steep roofs, stone lower walls and pinnacles match the nomination/photos in outline.
Wings read as plain long gables; the multiple cross-gables visible in both photos are missing and the junction looks gappy.
Mullioned window ranges are sparse/tiny and half-timbering is modelled as long dark bands, not studs/panels.
Footprint identity is confident by exact name; materials are plausible but upper walls need half-timber contrast.

## Re-judge after stage 5
Re-judge scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Mullioned ranges are still single tall gothic lights and half-timber studs are sparse/thin; subdivide ranges and densify studs/panels.
footprintProblem: none
Improvement vs prior 2.80: steep cross-gables on both wings (3+3, gothic windows, pinnacles) and stud/rail half-timbering replace plain gables and dark slabs.
No regression: window/cross-gable rhythm is regular and photo-evidenced; cross-gables project ~0.5 m past walls. Tower crenellation only on two sides, stone lower band thin.
