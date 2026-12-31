---
nrhp_ref: '90001071'
name: St. John's Methodist Church
state: delaware
county: sussex
city: Georgetown
address: Springfield Crossroads, jct. of SR 30 and Co. Rd. 47
gers_id: b89f3233-4863-457c-965c-b9fa70d6eaef
overture_version: 2
status: finished
lon: -75.3074493125
lat: 38.6819345125
eave_height_m: 4.3
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001071.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001071.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001071
anchor:
  lon: -75.3074493125
  lat: 38.6819345125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002a5206b3aed352c093eb014e4a574340f469ba43afd352c0aba399dd495743405f686446aed352c082305cc246574340ba015592abd352c099243bdb48574340c66757c6abd352c0f812cf7e4957434096879686abd352c0453a4db049574340498b8e3facd352c0c19778f64b5743401e1a16a3aed352c0b004ad1b4a5743402a5206b3aed352c093eb014e4a574340
  bbox:
  - -75.3075723
  - 38.6818469
  - -75.3073441
  - 38.6820057
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 52295190-afce-4a8a-83b8-0cff298aad33
  judge_agent: e4836605-7cbb-4236-a319-bc27f228e2e3
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001071 — St. John's Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 pp.1-2 + Photos pp.1,3 viewed (interior p.5). 'single-story Gothic-Revival frame building built in 1907...long, narrow rectangle...east/west axis with the main entry in the west gable end...mill-sawn weatherboards...steeply pitched gable roof...asphalt shingles...overhanging eaves and exposed decorative rafter ends. An exterior brick chimney is centrally located on both north and south walls. A two-story belfry tower with a steeply pitched pyramidal roof is found at the southwest corner...Three open, square-headed windows form an arcade in the belfry. A pent roof at the base of the steeple...steeple roof...wooden square-cut shingles painted white...tall, stained glass lancet window pierces the south side of the tower. A double door entrance...on the (west) front...tower. A matching northern entrance...northwest corner...small gable-roofed, single-bay extension...entrances flank a large, arched, Gothic, stained-glass window consisting of three lancet windows...south nave wall exhibits three stained-glass lancet windows, and the north nave wall contains four matching windows...rear (east) gable end displays a shallow, gable-roofed projection...apse...north and south side of the apse have a single...lancet.' Church hall north (80x20 ft CCC barrack) and cemetery south are NOT modelled.

## Match decision

Top candidate chosen: score 54.2, dist 6.3 m, area 190.1 m2, exact name 'Saint Johns United Methodist Church', 17.6x11.7 m outline with shallow east apse step. Northern candidate e630936d (253.1 m2, 18.1 m) rejected: that is the church hall north of the church per Sec.7. Identity confident.
Chosen GERS b89f3233-4863-457c-965c-b9fa70d6eaef v2, score 54.2, dist 6.3 m,
area 190.1 m2, Overture height 4.270501613616943, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Saint Johns United Methodist Church', evidence ['dist 6.3m', "name-sim 0.82 'Saint Johns United Methodist Church'"].
NRHP point [-75.30729048499995, 38.681875139000056] (never the anchor).
Anchor = footprint ring vertex-mean (-75.3074493125, 38.6819345125), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands and
   documented features; lettering not modelled.

Heights: eave 4.3 m, total 12.8 m. Nave eave 4.3 m / ridge 8.4 m, tower 7.6 m + white pyramidal spire to 12.8 m, from Photos pp.1,3 proportions; Overture height 4.27 m approx eave.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring/comments. Status held pending
independent judge.

## Judge reviews

# Judge — 90001071 (separate critical judge, did not sculpt)

Final scores: 4.0/3.5/3.5/3.5/4.0 = 3.7
Verdict: PASS
Largest discrepancy: White pyramidal spire is squat/wide and belfry arcade openings are weak versus the slender steeple in Photo 1.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Rendered candidate.gltf with pipeline/render_gltf_png.py and compared with cached nomination Text/Photos.

Identity: confident — exact Overture name 'Saint Johns United Methodist Church', 17.6x11.7 m outline with shallow east apse step; northern church hall correctly excluded. Long narrow nave, SW two-storey belfry tower, NW entrance extension, east apse and central exterior chimneys on both side walls match Sec.7/Photos 1-2. Openings counts exact and regular (3 south, 4 north lancets, triple-lancet west window flanked by entrances, tall tower lancet), though lancet geometry renders as distorted triangles and the three square-headed belfry arcade openings are barely legible. Pent roof at steeple base and eave band present; spire silhouette is the main simplification. White clapboard, dark asphalt roof and pale spire palette correct.
