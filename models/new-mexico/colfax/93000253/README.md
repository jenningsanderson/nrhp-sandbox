---
nrhp_ref: '93000253'
name: Maxwell--Abreu and North (Martinez) Houses
state: new-mexico
county: colfax
city: Cimarron
address: Jct. of NM 121 and Rayado Creek Rd., NW corner
gers_id: 7c61aebf-42a1-4a40-8f54-bb81c396fac7
overture_version: 2
status: finished
held_reason: null
lon: -104.93086568
lat: 36.367363
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000253
sculpt: sculpt.py
anchor:
  lon: -104.93086568
  lat: 36.367363
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f0c34142943b5ac0738813f3072f42401d22c907983b5ac091cfd0e4072f42409483d904983b5ac08613e2db052f42400806103e943b5ac068cc24ea052f424055e87239943b5ac0589bb5ca022f4240c7bdf90d933b5ac04059e7ce022f424079db9612933b5ac0334399fc052f42402d301ae8903b5ac003bffc04062f42400fd253e4903b5ac01692825d032f42405dbaee528f3b5ac028cf6163032f424099767b5a8f3b5ac06d3b6d8d082f424085831843943b5ac0a2c4f87a082f4240f0c34142943b5ac0738813f3072f4240
  bbox:
  - -104.9311542
  - 36.3672727
  - -104.9306228
  - 36.3674485
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000253 — Maxwell--Abreu and North (Martinez) Houses

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (Maxwell-Abreu from NE, east facade, NW corner). Maxwell-Abreu: adobe stucco, main block 147x20.5 ft east-west with wings south at centre and east, continuous gable red asphalt shingle roof with intersecting wing gables, eight brick chimneys 22 in square, east porch full width on turned posts with scrolled brackets, porch wrapping east half of north facade on octagonal posts, three 6/6 windows east half of north facade, bay window at south end of east wing with dentils, south porch between wings. North/Martinez house about 180 ft north: three rooms east-west plus one-room north wing in L-plan, red shingle gables, tan stucco adobe, three chimneys, south principal facade porch across eastern two-thirds, 2/2 windows.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

Both contributing houses modelled. Maxwell-Abreu footprint 530.3 m2 outline (main E-W bar with south wings at centre and east) matches nomination plan exactly; North/Martinez footprint 71.4 m2 about 55 m/180 ft north matches nomination separation. Scores low (17.5/14.5) but shape+separation evidence strong. Accepted as two FOOTPRINTS.
Chosen primary GERS `7c61aebf-42a1-4a40-8f54-bb81c396fac7` v2, area 530.3 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-104.93086568, 36.36736300), never the NRHP point (-104.93088728499998, 36.36770190800007).

Additional footprints modelled (same nomination):
- `2345939e-9f1b-4c11-a25b-0d4f764cac6b` v2, area 71.4 m²

Identity concerns: strong by plan shape and 180 ft separation despite low scores; Martinez outline simplification flagged.

Footprint problem: Martinez outline is a simplified rectangle (nomination L-plan with north wing); modelled as main block + north wing at footprint centre. Maxwell porches merged into outline extents.

## Model / stages / palette / heights

Frame: u east at 0.5deg, v north; Maxwell-Abreu main bar v[0.8,9.3] with south wings, Martinez house centred near (-7,68.7) in this frame.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 3.6 m / total 5.4 m. Eave 3.6 m/total 5.4 m from one-story form and photos; Overture heights 2.96/2.70 m flagged as low.
Gaps/inference: eight chimneys reduced to six modelled on Maxwell-Abreu; turned/octagonal posts as plain columns; dentils omitted.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Judge reviews

# Independent judge — colfax 93000253 Maxwell--Abreu and North (Martinez) Houses

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/93000253-sheet.jpg, 93000253-render.png) and compared with nomination Section 7 text (cache-nm6/93000253-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/93000253-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Martinez house L-plan simplified to rectangle and Maxwell-Abreu bay window/dentils/chimney count (6 of 8) simplified; detail tiny at 180ft separation scale.
footprintProblem: merged

## Evidence critique
Both houses, red gable roofs, wraparound porches and plan/separation match nomination/photos well. Borderline pass; porches merged into outline extents.
- Massing/roof 4: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 3.5: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 3.5: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 3.5: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 3: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: met.
