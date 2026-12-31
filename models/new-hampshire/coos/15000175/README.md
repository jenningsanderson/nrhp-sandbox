---
nrhp_ref: 15000175
name: Burgess, George E., School-Notre Dame High School
state: new-hampshire
county: coos
city: Berlin
address: 411 School St.
gers_id: 1083c37c-fa96-41d1-bc3b-f2d94ca9d0a4
overture_version: 2
status: finished
lon: -71.1747005
lat: 44.4748275
eave_height_m: 9.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000175
sculpt: sculpt.py
anchor:
  lon: -71.1747005
  lat: 44.4748275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000bf8ddeba2ccb51c0eebbd86ac53c46408bf61d682acb51c01264a99ac53c464032f3d36e2acb51c00612143fc63c46406e14596b28cb51c0187d0569c63c464045dac69f28cb51c01b289595cb3c4640de509db32acb51c074fdcc6acb3c4640324ff8b62acb51c0ebd10ac2cb3c46402f6b62812fcb51c0bcc3375ecb3c4640e88dee7b2fcb51c08c8752d6ca3c4640e10cfe7e31cb51c07b1c61acca3c46408df7996931cb51c04ce6b397c83c4640e639c72533cb51c0b7f8ca72c83c464016623fd532cb51c09da1139dc03c464094e81b8730cb51c0c149e4ccc03c4640e71489ae30cb51c0245f09a4c43c4640c4b46fee2fcb51c09bd722b3c43c4640beaf80f82fcb51c083d7d3b3c53c4640476815472fcb51c0659016c2c53c4640352b36412fcb51c0e355d636c53c4640bf8ddeba2ccb51c0eebbd86ac53c4640
  bbox:
  - -71.1749968
  - 44.4746281
  - -71.174342
  - 44.4749682
publishable: true
held_reason: null
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 96a67e14-539c-4893-a3c9-17b0fa3efe3a
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000175 — Burgess, George E., School-Notre Dame High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

Two-story eleven-bay center section on raised foundation, Neoclassical brick, metal cornice, tapered membrane roof, low stepped parapet over center bay/entry, granite water table, rusticated first story, brick quoins second story, splayed lintels with keystones, elliptical arched second-story entry window, 1949 two-story east classroom wing (3-bay, paired 6/6), 1953-54 west classroom wing + 3-plus-story convent. Text (74pp, photos embedded) + 1-page Photos PDF.

## Match decision

confident: point-in-footprint score90, name 'Notre Dame Apartments', 1123.8m2 center+wings+convent outline. Chosen GERS `1083c37c-fa96-41d1-bc3b-f2d94ca9d0a4` v2, score 90.0,
dist 0.0 m, area 1123.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.1747005, 44.4748275), never the NRHP point
(-71.17459599999995, 44.474785000000054).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/domes/turrets, porch/steps as documented.

5. Fix round stage-5 (judge 3.40, convent above centre / wings plain slabs): convent lowered from 11.0 m to 10.0 m eave (below the centre parapet) with its own cornice and three-story south/east windows; east wing given paired 6/6 sash with lintels, west classroom wing given paired front windows (was a blank slab). Rusticated first story modelled as horizontal groove bands on centre and both wings, second-story brick quoins at centre corners, splayed lintels with keystones over every front window, stepped parapet given lower side steps and cap. Regression check: eleven-bay centre rhythm and elliptical-arched centre window retained, sash sizes regular.

Heights eave 9.0 m / total 10.2 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 15000175 Burgess, George E., School-Notre Dame High School
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Convent/west wing rises above the 11-bay centre and wings read as plain slabs; lower/ articulate wings and add rustication, quoins and keystoned lintels.
footprintProblem: complex

Point-in-footprint 'Notre Dame Apartments' identity is confident, but the 1124m2 outline merges centre, both classroom wings and convent.
Eleven-bay centre with elliptical-arched centre window, stepped parapet and granite bands matches the nomination rhythm.
East/west wings get only generic 3-bay windows; paired 6/6 sash, splayed lintels/keystones and second-story quoins are absent.
Photos PDF is not digitized, so judgement rests on Section 7; brick palette and flat membrane roofs are correct.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Convent roof (10.4m) still essentially equals centre parapet cap (10.42m) and wings remain boxy slabs from side/rear; lower convent or document heights.
footprintProblem: complex
East/west wings now have paired sash, west wing is no longer blank, and rustication bands, second-story quoins, keystoned lintels and stepped parapet read in render; eleven-bay centre and elliptical arch retained without regularity regression.
Centre roof is still a flat slab rather than tapered membrane and rustication striping is heavy on wing side walls.
Improvement vs prior mean 3.40 (+0.20); pass bar met.
