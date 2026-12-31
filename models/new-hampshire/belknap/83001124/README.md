---
nrhp_ref: 83001124
name: Alton Bay Railroad Station
state: new-hampshire
county: belknap
city: Alton
address: NH 11
gers_id: 1e0da692-ef46-4b1f-9c14-d639513ae7be
overture_version: 2
status: finished
held_reason: null
lon: -71.2375802
lat: 43.4734352
eave_height_m: 3.6
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001124
sculpt: sculpt.py
anchor:
  lon: -71.2375802
  lat: 43.4734352
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f72b538234cf51c05770896d9cbc45401afcfd6236cf51c00a21318b9abc4540b66ad78434cf51c01e56139f96bc4540939a2ca432cf51c06ba56b8198bc4540f72b538234cf51c05770896d9cbc4540
  bbox:
  - -71.2376945
  - 43.4733466
  - -71.2374659
  - 43.4735238
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 91abef9a-2b42-41ac-b9f7-b2bf939eaa31
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001124 — Alton Bay Railroad Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story Shingle Style wooden station, rectangular, gable roof flaring eaves; west street/track porch under main gable, attached shed-roof porch north+east lakeside; shingle walls/asphalt roof, pent across gables; west wall central 3-sided office projection, 3-bay sections each side with paneled doors, 1/1 sash, diamond-paned horizontal window; west roof gabled dormer 2 windows + semaphore; south/north triple windows + 2 diamond gable windows; east triple + pair diamond windows; tall brick chimney east roof slope. Photo 1 south gable viewed.

## Match decision

CONFIDENT top candidate 1e0da692 score39.3 dist0.7m area180.4m2; bandstand candidate rejected by name.
Anchor = footprint ring vertex-mean (-71.2375802, 43.4734352), never the NRHP point
(-71.23767465499998, 43.47343426900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 124°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/steps as documented;
   lettering/sign text not modelled.
5. Fix (stage-5, judge 3.20 HELD): asymmetric extended gable rebuilt as symmetric main gable with flaring eaves; attached shed porches with decks/columns on west (+v) and lakeside (-v) sides, pent roofs on brackets across both gable ends; diamond-paned windows (gable pairs, east pair, west horizontal), 3-sided office projection. Regression check: door/window rhythm and semaphore/chimney retained.

Heights eave 3.6 m / total 7.5 m. Eave 3.6/total 7.5m from 1.5-story form + Photo 1 gable proportion; chimney to 8.1.
Gaps/inference flagged in match decision; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83001124 Alton Bay Railroad Station
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Rebuild flaring gable and attached shed porches on north/east/west with diamond-paned windows.
footprintProblem: none
Rectangular shingle station and central office projection are present, but asymmetric extended gable dominates massing.
Door/window rhythm is plausible; diamond horizontal/gable windows are generic rectangles.
Semaphore and chimney are good silhouette details; porch roofs/columns float or are missing on some sides.
Confident top candidate; footprint fit good despite porch geometry errors.

## Re-judge after stage 5
Re-judge scores: 3/4/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Make tall chimney brick rather than wall-colored; main roof still reads pyramid-like from some angles.
footprintProblem: none
Symmetric flaring gable, grounded shed porches/decks/columns on both long sides, pent roofs on brackets, three-sided office projection and diamond-paned gable/east/west windows address the prior discrepancy. Door/window rhythm and semaphore retained; shingle/chimney materials remain generic. Improvement from prior mean 3.20.
