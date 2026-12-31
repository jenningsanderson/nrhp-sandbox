---
nrhp_ref: '82000305'
name: J. R. Shepherd House
state: idaho
county: bear-lake
city: Paris
address: 58 W. Center St.
gers_id: fd688841-e820-4598-8213-d9ee777be0de
overture_version: 2
status: finished
held_reason: null
lon: -111.40277250000001
lat: 42.227306166666665
eave_height_m: 6.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000305.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000305.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000305
sculpt: sculpt.py
anchor:
  lon: -111.40277250000001
  lat: 42.227306166666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006500a8e2c6d95bc0ac915d69191d45404dbed9e6c6d95bc0dae1afc91a1d45401c06f357c8d95bc03aeae8b81a1d45409450fa42c8d95bc05bd3bce3141d4540598638d6c5d95bc0fbca83f4141d4540e23b31ebc5d95bc07c0dc171191d45406500a8e2c6d95bc0ac915d69191d4540
  bbox:
  - -111.402853
  - 42.2272
  - -111.4027
  - 42.22738
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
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

# 82000305 — J. R. Shepherd House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Full two stories Queen Anne, essentially rectangular, shallow ell left front, square bays west and southeast, octagonal bay east, right-of-center front door through gabled porch entry, porch around right side with tent-roofed gazebo at corner; main block steeply hip-roofed, ells/bays gabled; stone foundation, narrow shiplap first story, shaped shingle second story/gable; round light east, small attic light front gable, one-over-one sash; single-story hipped rear porch left; one interior chimney centered behind peak. Photo from south.

## Match decision

Point-in fd688841 v2 score90 dist0 area217m2 bbox12.6x19.9; south main block plus NW rear section match plan. Rejected candidates 22m+ west (Budge side).
Candidate fd688841-e820-4598-8213-d9ee777be0de v2 score 90.0 dist 0.0m area 217.2m2.
Anchor = footprint ring vertex-mean (-111.40277250000001, 42.227306166666665), never the NRHP point
(-111.40282495899999, 42.22729080300007).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 6.2 m / total 10.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Porch spindle/baluster detail simplified to columns/rail; bargeboard aprons omitted.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Upper-storey shingle and roof share one dark material, merging eaves; some sash missing and cross-grids invented
footprintProblem: none

South elevation recognisably matches photo: steep hip main block, front gable ell, right-of-centre gabled entry, wraparound porch with tent-roofed gazebo, chimney, round east light, cream shiplap below dark shaped-shingle upper storey. Footprint 217 m2 is filled by main block plus rear section with no dominating plinth. Openings are proud dark sash but sparse on sides/rear and carry invented cross mullions; porch spindlework simplified. Meets pass threshold.
