---
nrhp_ref: '00000510'
name: US Post Office--Alamogordo
state: new-mexico
county: otero
city: Alamogordo
address: 1101 New York Ave.
gers_id: fc7ca587-2076-411e-9488-bddd09bb16e4
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.95948466
lat: 32.90096429
eave_height_m: 8.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000510.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000510.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000510
sculpt: sculpt.py
anchor:
  lon: -105.95948466
  lat: 32.90096429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000001a76ce05647d5ac072022e23507340407f3b3f7b647d5ac01e04d31f507340404ab2b38d647d5ac0b0d9db775673404071506793687d5ac003aa245756734040e2ac889a687d5ac0c124f0e258734040e73576896a7d5ac04aacd6d358734040ed3a657f6a7d5ac02ee7525c55734040c345eee96a7d5ac0dae8f75855734040888961e26a7d5ac082a966d652734040d5f896836a7d5ac0d6a7c1d9527340404c5aa7806a7d5ac0b2eb83d151734040601624c7677d5ac0d06053e751734040adf886c2677d5ac0a7b9cb34507340403cf5edc9687d5ac0d73d682c5073404041fadcbf687d5ac0c17dd3aa4c734040ebda28fc637d5ac07fea69d14c7340401a76ce05647d5ac072022e2350734040
  bbox:
  - -105.9596505
  - 32.9007772
  - -105.9592276
  - 32.9011501
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000510 — US Post Office--Alamogordo

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1938 two-story Spanish-Pueblo Revival post office/federal building, stucco rounded edges, stepped parapets, vigas/canales, east entrance portale with three arches, five second-story bays above portale, south elevation eight bays, square tower at NE of south mass, carved wood doors, 4/4 windows. Photos 1-4 viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `fc7ca587-2076-411e-9488-bddd09bb16e4` v4, score 90.0, dist 0.0 m,
area 1041.8 m², sources Microsoft ML Buildings, Overture name None.
score 90.0 point-in-footprint; footprint includes 1961/1986 rear additions, model is 1938 main mass within it.
Anchor = footprint ring vertex-mean (-105.95948466, 32.90096429), never the NRHP point
(-105.95933367099997, 32.90091995500006).
Footprint problem: merged/complex: footprint 1042m2 includes additions; main-mass dims approximated inside footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 32×30 m main block on footprint axes
   (u at -90°, front at +v, centre offset 0,0), roof flat, plus documented wings/towers where present.
2. Openings/features: 5 front bays, 8 side bays, 2 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 8.0 m / total 9.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: projecting 3-arch portale mass with vigas/flanking arches, stepped parapets, taller square tower, tall 4/4 windows, stepped T-plan rear additions traced, rear/party window rows removed, dark glazing. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
removed detached floating rear window panel (Rt row now main-mass only), projecting portale piers recess the arches, cream stucco/gravel roof via baseColorFactor+light stucco texture; merged additions demoted (low rear masses unchanged, no rear openings). Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
