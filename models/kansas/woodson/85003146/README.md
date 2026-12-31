---
nrhp_ref: '85003146'
name: Stockbrands and Kemmerer Department Store
state: kansas
county: woodson
city: Yates Center
address: 100 E. Rutledge
gers_id: 030c6725-cc92-4dd9-ab09-d807407e92f1
overture_version: 1
status: finished
held_reason: null
lon: -95.73221658
lat: 37.88110424
eave_height_m: 9.6
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003146
sculpt: sculpt.py
anchor:
  lon: -95.73221658
  lat: 37.88110424
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000053e68b62deee57c09d2b4a09c1f042407e5d3c72daee57c0147651f4c0f04240a2a9e859daee57c056b0d705cdf04240653d10b4ddee57c061e8c715cdf04240a0b1e54bdeee57c06eb02605ccf0424053e68b62deee57c09d2b4a09c1f04240
  bbox:
  - -95.7323233
  - 37.8808885
  - -95.7320771
  - 37.8812587
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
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

# 85003146 — Stockbrands and Kemmerer Department Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1904 two-story red-brick commercial building SE corner Main/Rutledge, diagonal NW corner entrance, ~75ft EW x150ft NS, north+west fronts brick/stone trim, 1st plate-glass display windows+transoms in cast-iron frame: 5 bays north (4 display, easternmost 2 doorways), west 5 display bays then 50ft plain brick then 25ft south section doorway between displays; 2nd round-arched 1/1 windows clustered/single stone crowns+stringcourse, corbelled brick cornice/parapet, flat roof, rear S/E rough sandstone. Photo north/west viewed, sign band 'LIGHT HARDWARE COMPANY' (lettering not modelled).

## Match decision

Chosen GERS score 90.0 point-in-footprint dist 0 area 859.5m2 margin 52.8 over eastern neighbour 9a32a584 sharing east wall (adjacent building, rejected); footprint 21.6EWx40.9NS with diagonal NW corner cut matching nomination vs stated 75x150ft approx. Identity confident.
Anchor = footprint ring vertex-mean (-95.73221658, 37.88110424), never the NRHP point
(-95.73211268199998, 37.88099075100007). Candidate score 90.0, dist 0.0 m,
area 859.5 m², sources OpenStreetMap.

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.6×40.9 m block on footprint axes
   (u=EW, v=NS, angle 0°), roof/tower/pavilion massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign/tablet bands
   as documented; lettering not modelled.

Heights eave 9.6 m / total 10.1 m from nomination form and
photo proportion (see sculpt.py docstring). Wall [0.56, 0.28, 0.21, 1], roof [0.36, 0.34, 0.32, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Independent judge — 85003146 Stockbrands and Kemmerer Department Store

Scores: 4/3/3.5/3/4 = 3.5
Verdict: PASS
Largest discrepancy: North second-story arched windows are undercounted (seven modelled versus the grouped single/pair/triple rhythm of about nine plus the diagonal pair in the photo), and the plain rough-sandstone rear walls are given invented arched windows in red brick.
footprintProblem: none

Evidence: Section 7 (1904, two-story red brick, diagonal NW corner entrance, ~75x150 ft, north/west plate-glass display windows with transoms in cast-iron frame — five north bays with two doorways in the easternmost, five west display bays then 50 ft plain brick then a 25 ft south section with doorway between displays — round-arched 1/1 second-story windows with stone crowns/stringcourse, corbelled brick cornice/parapet, flat roof, rough sandstone rear S/E) and north/west photo with 'LIGHT HARDWARE COMPANY' sign band, compared with candidate render and sculpt.py.
Critique: Massing/roof 4 — long flat-roofed block with parapet and diagonal corner cut reads correctly. Openings/bays 3 — display bays, diagonal door and west plain-wall section are right, but north arched count is short, easternmost bay has one doorway not two, and rear openings are invented. Features 3.5 — sign bands on both street fronts and corbelled cornice band present; transom/cast-iron subdivision and the small roof chimneys in the photo are missing. Materials/color 3 — red brick/stone trim correct on street fronts, rear should be rough sandstone, not brick. Footprint fit 4 — point-in footprint, diagonal corner matches, dimensions approximately stated size, identity confident.
Regression/detail check: Openings regular and evenly spaced, no overlapping complexity; silhouette checked — flat roof/parapet correct, no dormers/spires, signage as blank band (lettering not modelled), small chimneys omitted as noted.
