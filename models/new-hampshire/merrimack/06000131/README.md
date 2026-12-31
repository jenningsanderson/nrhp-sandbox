---
nrhp_ref: 1572953
name: Contoocook Railroad Depot
state: new-hampshire
county: merrimack
city: Hopkinton
address: 868 Main St.
gers_id: ea971d3c-390c-4962-868f-2826c3fbb7eb
overture_version: 2
status: finished
lon: -71.7131715
lat: 43.2227446
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000131
sculpt: sculpt.py
anchor:
  lon: -71.7131715
  lat: 43.2227446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ab4f83b3a5ed51c086449039859c4540636f7374a6ed51c0bdd98b0d829c4540c4c83780a3ed51c03558dd8f809c45400ca947bfa2ed51c0fec2e1bb839c4540ab4f83b3a5ed51c086449039859c4540
  bbox:
  - -71.7132846
  - 43.2226734
  - -71.7130583
  - 43.2228157
publishable: true
held_reason: null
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
  sculptor_agent: 82f003b5-58c0-47ff-8a6a-9da2d04a24b0
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000131 — Contoocook Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.
Identity: assumptive (exact name+length; point 39.5m off).

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Contoocook Depot 1849, rectangular 50'5in x 24'5in, axis east-west parallel tracks, stone/brick foundation, brick chimney north of ridge west/centre, wood frame 1.5 stories gable roof, clapboard walls wood shingle roof, 6/6 sash flat casings peaked head casings, deep eaves rafter tails ~6ft on long sides, south entrance/waiting rooms, north track side asymmetrical doors/windows around three-sided central bay window, both ends two first-story + two gable windows, semaphore mast in front of bay. Photo viewed (south/east, two-tone walls, deep eaves).

## Match decision

Chosen GERS `ea971d3c-390c-4962-868f-2826c3fbb7eb` v2, score 25.5, dist 39.5 m,
area 173.9 m², sources OpenStreetMap, Microsoft ML Buildings.
REASSIGNED to named ea971d3c 'Contoocook Railroad Depot' 173.9m2 15.5x11.3m (building 15.4x7.4m + platform/eaves) dist39.5m name-sim1.00. REJECTED top f5b3cf36 138.1m2 dist9.6m unnamed south building and gazebo 4cb00061. identity_held: assumptive by exact name+length, NRHP point offset SE.
Anchor = footprint ring vertex-mean (-71.7131715, 43.2227446), never the NRHP point
(-71.71259723299994, 43.22264708500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at -19.0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/sign/semaphore as documented; lettering not modelled.

Heights eave 3.8 m / total 6.8 m. Eave 3.8m/ridge 6.8m from 1.5-story form, deep eaves and photo proportion; footprint depth includes platforms.
Unseen elevations follow the documented rhythm; merged-footprint subdivisions
and assumptive identity are flagged above. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 06000131 Contoocook Railroad Depot
Judge agent: separate judge (session 0495193e-2956-499a-8070-784d2540f5b3)
Scores: M/O/F/Mat/FP = 4/4/4/4/4 = 4.00
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Deep eaves/rafter tails and peaked window casings are only approximated; add bracketed eave detail.
footprintProblem: none
50ft gable depot inset correctly within platform-inclusive footprint, with platforms both sides and three-sided north bay.
Asymmetric north doors around bay, regular south/end windows, brick chimney and semaphore mast/arm match text/photo.
Two-tone wall band and wood-shingle roof color present. Exact-name reassignment is convincing despite 39.5m NRHP point offset.
