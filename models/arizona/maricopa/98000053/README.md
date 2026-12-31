---
nrhp_ref: '98000053'
name: Rittenhouse Elementary School
state: arizona
county: maricopa
city: Queen Creek
address: Ellsworth Rd., 1 mi. N of Rittenhouse Rd.
gers_id: 581bffc7-ddbd-44ab-9be8-b50bf6a1aa2e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.63430567500001
lat: 33.262706375
eave_height_m: 4.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000053
sculpt: sculpt.py
anchor:
  lon: -111.63430567500001
  lat: 33.262706375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b3d0ce6996e85bc0b2d073b0a3a140405e1f8c8e9ae85bc0539a289da3a1404099c40f849ae85bc07aa290099da140402416e75e96e85bc04419051c9da14040b3d0ce6996e85bc0b2d073b0a3a14040
  bbox:
  - -111.6344334
  - 33.2626049
  - -111.6341779
  - 33.2628079
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000053 — Rittenhouse Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1925 one-story red-brick Spanish Colonial Revival school (Queen Creek Elementary), original five rooms, two historic classroom wings added to rear making U-plan, modern infill between wings with rolled asphalt roof, asphalt shingle main roof, wood 6/6 double-hung windows with operable transoms, paired wood entrance doors with semicircular transoms, brick corner pilasters with eave returns, raised floor with concrete steps, several corbelled brick chimneys. Photos 1-4 viewed.

## Match decision

Rejected nearest 30.0m2 rectangle at 17.3m (shed/pump house scale, not a five-room school). Chosen 522.5m2 footprint named San Tan Historical Society (the school's museum use), dist 26.4m, score 13.6, height 6.0m. identity_held: score<34 and dist>25m, chosen by name+size convergence.
Chosen GERS `581bffc7-ddbd-44ab-9be8-b50bf6a1aa2e` v1, score 13.6, dist 26.4 m,
area 522.5 m², sources OpenStreetMap, USGS Lidar.
Anchor = footprint ring vertex-mean (-111.63430567500001, 33.262706375), never the NRHP point
(-111.63435463099995, 33.26304558900006).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   every range roofed (gable/hip/shed/flat-parapet as documented, valleys at junctions).
2. Openings/features: dense strip-panel openings (≤1.1 m wide) on modelled outer
   walls only, doors/porches/balcony/breezeway as documented; accent is dark glass only.
3. Refinement: parapets, vigas/trellis/pilasters, chimneys capped within total height,
   pale flat-roof insets; terracotta only where documented.

Heights eave 4.2 m / total 5.6 m. WALL [0.55, 0.3, 0.22, 1], ROOF [0.36, 0.34, 0.32, 1],
texture brick; write_model stage=3 with texture/wall-color from stage 3.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 98000053 Rittenhouse Elementary School

Independent judge (did not sculpt). Evidence: cache-az8-14 nomination Text Section 7 + Photos 1-4, README/sculpt.py palette WALL [0.55,0.30,0.22] brick / ROOF [0.36,0.34,0.32], candidate.gltf render. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass mean>=3.5, none<3, footprint>=3. Identity cap noted: score 13.6/26.4 m, but named San Tan Historical Society footprint + size convergence supports identity; footprint capped at 3.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: model is a near-square U/courtyard block under a dominant dark hip roof with pale infill, while photos show a long low one-story school front with low-pitched roof, arched central entry and eave returns; rear wings/infill overwhelm the historic front
footprintProblem: complex

## Critique
Red brick, grey asphalt roof, tall regular 6/6-type window rhythm, arched doors, corner pilasters and corbelled chimneys are present; palette/texture choice is correct. But windows are dark X panels without transom legibility, arched entries appear on multiple faces diluting paired-door front, raised floor/steps and pilaster eave returns are token, chimneys barely rise. U-plan/modern infill is documented, yet render makes infill a pale courtyard roof rather than subordinate rolled-asphalt infill.

## Regression / detail check
Window regularity good, scale tall but school-like; silhouette roof too high/hipped vs photos, chimneys present but underscaled, no dormers/signage expected.

## Re-judge (stage-5, separate re-judge)
Candidate hash verified equal to rounds/stage-5.gltf (md5 9cecd661bd792a6a801aeeb52bc6a299); no rebuild needed. Compared stage-5 render vs cache-az8-14 Section 7/photos 1-4 and vs stage-3. Identity cap retained at footprint 3: score 13.6/26.4 m offset by named San Tan Historical Society footprint + size convergence; fix did not change footprint.
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: near-square U/courtyard complex under broad dark roofs still overwhelms the long low one-story school front with arched central entry and eave returns seen in photos; subordinate infill roof now reads as a large dark central pyramid/hip mass
footprintProblem: complex
Critique: Stage-5 improves on stage-3: pale courtyard infill is replaced by a lower dark rolled-asphalt infill set back from the front with an open courtyard strip, front hip is lower, and red brick/grey asphalt palette, tall regular window rhythm, transom band, arched doors, pilasters, and corbelled chimneys are present. Windows remain dark X panels without 6/6/transom legibility, arched entries on multiple faces dilute the paired-door front, raised floor/steps and pilaster eave returns are token, and chimneys barely rise.
Regression/detail: No complexity regression vs stage-3 — infill subordination and lower roofs are evidence-based, window regularity retained; silhouette still too roof-heavy vs photos, chimneys underscaled, no dormers/signage expected.
