---
nrhp_ref: 66000028
name: MacPheadris--Warner House
state: new-hampshire
county: rockingham
city: Portsmouth
address: Chapel and Daniel Sts.
gers_id: 2c972dff-7647-49ff-953a-5956ce6ce9c3
overture_version: 2
status: finished
lon: -70.754894725
lat: 43.0779246625
eave_height_m: 7.2
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000028.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000028.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000028
sculpt: sculpt.py
anchor:
  lon: -70.754894725
  lat: 43.0779246625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000350fbb4a52b051c032f26899fb894540771b8af150b051c0db76908df689454090bfb4a84fb051c08159a148f7894540f542a6214fb051c0fe32ce95f78945401431db044eb051c034a2b437f889454031ba17f34eb051c0a36593b2fb894540b90a181351b051c01b40097dfa89454059750c7e51b051c097b7d90efc894540350fbb4a52b051c032f26899fb894540
  bbox:
  - -70.7550227
  - 43.0778367
  - -70.7547619
  - 43.0780047
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000028 — MacPheadris--Warner House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1718-23 MacPheadris-Warner, 2.5-story brick Flemish bond 15in walls, belt course, modillion cornice slightly overhanging eaves, main doorway segmental pediment Corinthian pilasters, west pair brick chimneys joined parapet above roofline, single east stack, low gambrel (replaced parallel gables) balustrade at break + cupola, center-hall plan, scullery wing north. Photo viewed: west/front brick elevation, 5 bays, gambrel, cupola, end chimneys.

## Match decision

confident: top score92.8 dist2.2 area218.2; L footprint main block + north scullery wing; second 144.3 NW neighbour rejected by score/distance. Chosen GERS `2c972dff-7647-49ff-953a-5956ce6ce9c3` v2, score 92.8, dist 2.2 m,
area 218.2 m². Anchor = footprint ring vertex-mean (-70.7548947, 43.0779247),
never the NRHP point (-70.75489238066724, 43.07799404379317).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at -68°).
2. Openings/features: bay rhythm, doors/windows/dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, cupola/balustrade as documented.

5. Fix: hip replaced by low gambrel (steep lower slope to break at 8.9 m, shallow upper slope to 9.7 m ridge) with balustrade at the break; door centred in regular 5-bay centre-hall facade (bays 0.1/0.3/0.5/0.7/0.9), pediment/steps re-centred; front windows flat/segmental not full arches; brick deepened.

Heights eave 7.2 m / total 10.5 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos sufficient (Photos PDF placeholder where noted; photos in Text PDF).

## Judge reviews

# Judge review — 66000028 MacPheadris--Warner House
Judge agent: separate judge (76c8ce00-9615-4cd3-a97c-5c9b19937a32)
Final scores: 2/3/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Low gambrel with balustrade at break modelled as hip roof; rebuild gambrel profile, centre door in 5-bay facade.
footprintProblem: none
Brick 2.5-story block, north scullery wing, paired west chimneys with parapet, east stack and cupola present, but roof form wrong.
Door at t=0.42 off-centre for centre-hall 5-bay facade; all-arch windows overstate segmental/flat openings.
Belt course and modillion brackets token; brick reads beige in render, rails float on hip slope.
Confident match, L-plan fits 218.2 m2 footprint.

## Re-judge after stage 5
Re-judge scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Scullery wing side is largely blank and modillion/belt detail remains token; cupola is small against the gambrel.
footprintProblem: none
Improvement vs prior 3.00: low gambrel with balustrade at the break replaces hip, door is centred in a regular 5-bay facade, front openings are flat/segmental, and brick is deepened.
No regression vs stage 3: rails now sit at the documented break rather than floating on a hip; paired chimneys/parapet and east stack retained.
