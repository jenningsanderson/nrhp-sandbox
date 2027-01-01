---
nrhp_ref: '90000572'
name: Arlington Methodist Episcopal Church, South
state: georgia
county: calhoun
city: Arlington
address: Pioneer Rd. at Dogwood Dr.
gers_id: 602d71b7-0f0d-47c3-bfda-cbb80623c351
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.72735054
lat: 31.4391963
eave_height_m: 8.2
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000572.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000572.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000572
sculpt: sculpt.py
anchor:
  lon: -84.72735054
  lat: 31.4391963
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000006f126648c2e55c094066d286b703f40d683937e8c2e55c016b13ed46c703f4048e988328a2e55c0445db57c6e703f404ed4d2dc8a2e55c0b67d344179703f401c2785798f2e55c02fa699ee75703f405814c0de8e2e55c0a585cb2a6c703f40dbf813958d2e55c0c20e08196d703f40ff2db76a8d2e55c05864856c6a703f4006f126648c2e55c094066d286b703f40
  bbox:
  - -84.727507
  - 31.4391239
  - -84.7271849
  - 31.4393502
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7ea453e9-37c2-4583-896e-1bcd7c5c23ed
  judge_agent: af25f5ea-612d-480f-9311-b79bd9ebb779
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000572 — Arlington Methodist Episcopal Church, South

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge. Stage-3 judge (JUDGE.md): 3.00 HELD, largest discrepancy: towers squat/wide with shallow caps; tall tower needs steep spire, front gable/art-glass emphasis.

## Evidence

1908-09 Arlington Methodist Episcopal Church, South: red-brick Romanesque Revival church, two front towers of different sizes (taller includes main entrance into diagonal-axis sanctuary), Akron-plan overflow/Sunday-school rooms adjacent, art-glass windows, round-arched openings with brick arches, heavy compact massing, asymmetrical towers, asphalt roof, brick foundation. Photos 1-2 viewed: smaller tower with pyramidal cap and paired arched openings, taller tower with steep spire, paired arched belfry windows, arched doors on two faces (diagonal entrance), large arched art-glass window and paired upper windows on front gable facade between towers, side gable wing beyond tall tower.

## Match decision

Chosen score 36.2 (>=34), dist 3.8 m, area 511.5 m2, margin 20.1 over southern neighbour; 32.3x27.2 m irregular ML outline fits church+Akron rooms. Identity confidence moderate-high; footprint shape noisy, frame rotated -10 deg to front facade, towers at front corners.
Chosen GERS `602d71b7-0f0d-47c3-bfda-cbb80623c351` v4, score 36.2, dist 3.8 m,
area 511.5 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-84.72735054, 31.43919630), never the NRHP point
(-84.72717324599995, 31.439306341000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses/roof/towers as documented (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/cupola/spire/signage as documented;
   lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): towers narrowed and raised (tall 14.6→15.8 m walls, steep spire to 21.0 m; smaller pyramidal cap to 15.2 m, differentiated), sanctuary front gable steepened (ridge 12.4→13.6 m), side hips lowered, art-glass window enlarged with arch-surround piers.
   Regression check vs stage-3: change is targeted at the discrepancy only; window/bay regularity preserved, no complexity without evidence.

Eave 8.2 m / tall-tower spire total 21.0 m from photo proportion (stage-5 steep spire, tower ~2.6x eave); Overture height 5.07 m not used.
Gaps/inference: ML footprint outline irregular - massing is a rectangular interpretation inside it; which street facade is 'front' inferred from photos (modelled south in local frame); art-glass colour inferred; rear/Akron-room elevations follow documented rhythm.

## Judge reviews

# Judge review - 90000572 (Georgia j-ga1, independent judge, local only)

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: asymmetrical towers read too squat/wide with shallow pyramidal caps; taller tower needs a steep spire and the front gable/art-glass facade between towers needs emphasis
footprintProblem: wrong-shape

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga1 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

Red-brick Romanesque Revival massing with two unequal front towers, diagonal-entrance doors on tall tower, large arched art-glass window, paired upper/belfry arches and Akron-plan side rooms are present in code and broadly match Photos 1-2. In render the sanctuary roof and side hip roofs form one heavy dark mass, front gable is not legible, tall-tower spire is a shallow pyramid rather than the steep spire in photos, and art-glass colour is a flat teal inference. Footprint is a noisy irregular ML outline (score 36.2); rectangular interpretation inside it is reasonable but shape fit is only moderate.
Regression/detail check: arched openings regular/paired; finials present, no signage/chimneys invented. Steepen tall spire, differentiate smaller pyramidal cap, and clarify front gable.

## Re-judge (Georgia rj-ga1, separate independent judge, local only)

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: front gable and large art-glass facade between the towers still read blank/illegible in render and the two tower caps remain similarly pyramidal, despite stage-5 steepening/raising
footprintProblem: wrong-shape

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Re-read Section 7, viewed cache-ga1 Photos 1-2 and fresh stage-5 render vs stage-3; candidate.gltf = rounds/stage-5.gltf. Red-brick Romanesque massing, two unequal front towers, diagonal-entrance doors, paired arched/belfry openings and Akron-plan side rooms present; sanctuary/side roofs still form one heavy dark mass and art-glass colour is a flat teal inference. Irregular ML footprint (score 36.2) is reasonably interpreted rectangularly but shape fit is only moderate.
Regression/detail check: arched openings regular/paired, finials present, no signage/chimneys invented; taller spire differentiated somewhat, no complexity without evidence. Sculpt.py not edited.
