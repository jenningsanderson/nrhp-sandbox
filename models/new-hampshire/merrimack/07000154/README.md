---
nrhp_ref: 1835116
name: Rolfe Barn
state: new-hampshire
county: merrimack
city: Concord
address: 16 Penacook St.
gers_id: 24491f92-29a8-42af-b35f-011e57ef387d
overture_version: 4
status: finished
lon: -71.5892754
lat: 43.2834205
eave_height_m: 5.0
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000154.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000154.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000154
sculpt: sculpt.py
anchor:
  lon: -71.5892754
  lat: 43.2834205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d1cdfe40b9e551c0a1d9756f45a445408a213999b8e551c061527c7c42a445407a6ccb80b3e551c09b1c3ee944a4454003ee79feb4e551c07442e8a04ba44540b41ce8a1b6e551c0eca694d74aa445406d7022fab5e551c04c1762f547a44540847ea65eb7e551c0056b9c4d47a44540a297512cb7e551c00c5c1e6b46a44540d1cdfe40b9e551c0a1d9756f45a44540
  bbox:
  - -71.589432
  - 43.283279
  - -71.589081
  - 43.283558
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 82f003b5-58c0-47ff-8a6a-9da2d04a24b0
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000154 — Rolfe Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.
Identity: confident (distance+dimensions, merged ells).

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Rolfe Barn late-18th-c double English barn seven bays, 85ft long x 33ft deep x 28ft high, long axis east-west oriented south, granite/stone foundation cellar openings east+west ends, clapboard weather walls, wide corner boards flat casings, two wagon openings in each drive bay with two-leaf doors south (hinged + exterior rolling), NW smaller two-leaf door, NE door obscured by north ell, fixed/sliding windows each elevation, north ell single-story 41x25ft clapboard asphalt roof east front three drive bays, leanto addition horizontal boarding. Photo viewed (south long side two drive doors, east gable end, north ell right).

## Match decision

Chosen GERS `24491f92-29a8-42af-b35f-011e57ef387d` v4, score 39.4, dist 0.6 m,
area 410.1 m², sources Microsoft ML Buildings.
Confident: top 24491f92 score39.4 dist0.6m 410.1m2 merged barn+north ell+leanto; south block 26.5x10.5m matches 85x33ft barn, NE block north ell.
Anchor = footprint ring vertex-mean (-71.5892754, 43.2834205), never the NRHP point
(-71.58921344999999, 43.283316239000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 18.0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/sign/semaphore as documented; lettering not modelled.

Heights eave 5.0 m / total 8.5 m. Eave 5.0m/total 8.5m = nomination 28ft height; north ell lower single-story.
Unseen elevations follow the documented rhythm; merged-footprint subdivisions
and assumptive identity are flagged above. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 07000154 Rolfe Barn
Judge agent: separate judge (session 0495193e-2956-499a-8070-784d2540f5b3)
Scores: M/O/F/Mat/FP = 4/4/3/4/4 = 3.80
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: North ell roof/form and sparse fixed windows are simplified; verify ell pitch and add cellar openings/end doors.
footprintProblem: merged
85x33ft main barn at 28ft height, two south wagon doors with track heads, corner boards and granite band match photo.
North ell three east drive bays and leanto subdivision fit merged footprint convincingly; identity confident dist 0.6m.
Window rhythm sparse but regular; clapboard/asphalt palette correct. No invented cupola/chimney.
