---
nrhp_ref: '83004211'
name: Cook, William H., Water Tank House
state: idaho
county: jerome
city: Jerome
address: SE of Jerome
gers_id: b8da6dc6-4b67-4e08-b195-dff061eaf58e
overture_version: 1
status: finished
held_reason: null
lon: -114.407957525
lat: 42.66650875
eave_height_m: 3.05
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004211.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004211.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004211
sculpt: sculpt.py
anchor:
  lon: -114.407957525
  lat: 42.66650875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000634ff16e1b9a5cc0d17af83251554540b0a1e58a1c9a5cc095be6b2b515545409e6406851c9a5cc0a2444b1e4f55454087b2a6681b9a5cc0dd00d8254f554540634ff16e1b9a5cc0d17af83251554540
  bbox:
  - -114.4079921
  - 42.666477
  - -114.4079229
  - 42.6665405
publishable: true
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

# 83004211 — Cook, William H., Water Tank House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Water tank house approx 14x20ft approx 10ft rubble walls, steep shingled gambrel roof wide eaves exposed rafters pointed ends, white clapboard gables, clapboard door offset left front, square windows opposite offset right/left walls, approx 12in white concrete lintels flush, narrower sills, attic floor exposed rafters, round metal tank formerly inside, red-brick chimney astride peak near facade, windmill tower left rear not modelled. Photo from southeast: true gambrel, white gable, chimney, windmill behind.

## Match decision

Named outline 'William H. Cook Water Tank House' 38m2/5.6x6.9m at 4.3m converges with documented 4.3x6.1m plus eaves. Chosen b8da6dc6-4b67-4e08-b195-dff061eaf58e v1 score 56.6, dist 4.3 m,
area 38.4 m2. Anchor = footprint ring vertex-mean (-114.4079575, 42.6665087),
never the NRHP point (-114.40789530399996, 42.66657330700008).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.05 m / total 5.9 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.36, 0.3, 0.26, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 1/3/2/2/4 = 2.40
Verdict: HELD
Largest discrepancy: The steep gambrel roof is exploded into floating separated planes over an open-topped stone box, with no white clapboard gables closing the ends.
footprintProblem: none

Section 7/photo: 14x20 ft tank house, 10 ft rubble walls, steep gambrel with wide eaves, white gables, offset-left clapboard door, square side windows, brick chimney astride peak. Model keeps wall box, door/window placement and chimney in a convergent named 38 m2 outline, but the roof geometry itself is broken in the glTF, verified across angles.

Fix round (stage-5): steep gambrel rebuilt true and closed: correct two-slope planes (no exploded/floating planes over open box), white clapboard gable profile strips closing both ends, wide eaves with kick, white barge trim on gable faces, red-brown chimney astride peak near facade; panelized.

Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Roof is red-brown rather than dark shingle and the cream gables show no clapboard texture over regularly coursed stone.
footprintProblem: none

Stage-5 fix visible: steep gambrel rebuilt true and closed with correct two-slope planes, cream clapboard gable profile strips closing both ends, wide eaves, offset-left front door, square side windows with pale lintels, and red-brown chimney astride the peak near the facade. Named outline converges with the documented 14x20 ft tank house plus eaves; no exploded-plane regression.
