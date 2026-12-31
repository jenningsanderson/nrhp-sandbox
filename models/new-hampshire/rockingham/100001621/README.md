---
nrhp_ref: 100001621
name: Emery Farm
state: new-hampshire
county: rockingham
city: Stratham
address: 16 Emery Ln.
gers_id: f757b639-ff0e-4aaa-9204-7b365872a64d
overture_version: 4
status: held
lon: -70.9178549875
lat: 43.0137211125
eave_height_m: 5.6
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001621.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001621.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001621
sculpt: sculpt.py
anchor:
  lon: -70.9178549875
  lat: 43.0137211125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004b332779bfba51c061df4e22c28145402d3421f7beba51c0ccf165fdc1814540b0575870bfba51c099bc0166be8145403411363cbdba51c0228c9fc6bd8145404c9bbba7bcba51c0f099362dc281454034fa2c2abdba51c085871f52c281454046f2f0f9bcba51c06c1107bfc3814540c238132ebfba51c04e82925dc48145404b332779bfba51c061df4e22c2814540
  bbox:
  - -70.9179366
  - 43.013604
  - -70.9177646
  - 43.0138051
publishable: false
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-0): assumptive polygon-overlap merged
  house+wing footprint 145.8m from NRHP point; verify identity against full polygon
  census (JUDGE stage-5 re-judge, mean 3.00 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-0): assumptive polygon-overlap
    merged house+wing footprint 145.8m from NRHP point; verify identity against full
    polygon census (JUDGE stage-5 re-judge, mean 3.00 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001621 — Emery Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

Emery Farm c.1740 farmhouse: 2.5-story side-gabled center-chimney, main approx 37x22ft + shallow 2-story rear (west) projection 8ft, 3-bay east facade to Emery Lane center 4-panel door sidelights hood, 6/6 sash upper smaller to eaves, north gable center openings + 1-story porch on stilts, south gable 2+1+attic windows, clapboards near ground stone/concrete foundation, sheet-metal gable roof large central brick chimney, offset southwest 2-story wing brick foundation flat-ish metal roof narrow chimney 2 upper + 2 lower front windows door by main block hip hood. Barn south separate. Text+embedded photos (Photos PDF placeholder).

## Match decision

Identity: assumptive identity_held. Polygon-overlap tie score30 all five. Chosen f757b639 area227.7 eastmost N-S merged house+wing footprint (facade east to lane, main+leanto+wing area) - ASSUMPTIVE identity_held. Rejected 717b8525/b9a505aa long E-W 22-25m gablefront barn forms west/southwest, b3aa65df shed, c6a47f91 12.8x8.9 h9.56 far-west block (possible neighbor/auxiliary; size alone fits main but west-of-fields position contradicts lane-front house). Rematch with full polygon census recommended.
Chosen GERS `f757b639-ff0e-4aaa-9204-7b365872a64d` v4, score 30.0, dist 145.8 m,
area 227.7 m². Anchor = footprint ring vertex-mean
(-70.9178549875, 43.0137211125), never the NRHP point (-70.91949971028757, 43.014449893311024).

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof forms per nomination (frame u at 90°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/belfry/dormers as documented.

Eave 5.6/total 8.7m 2.5-story center-chimney form; identity assumptive, see match. Unseen elevations follow documented rhythm. Mapillary not used.

## Stage 5 fix

5. Identity remains assumptive/identity_held (145.8 m, merged footprint) — not fixable in geometry, rematch still recommended. Geometry honesty fixes: main block at documented ~37x22 ft depth inside the merged footprint with shallow 8 ft rear projection, centre chimney re-centred; southwest wing given its flat-ish metal shed roof (was steep gable); north-gable 1-story porch on stilts added (protrudes beyond outline, flagged); rear/west and wing-end openings added (were blank).

## Judge reviews

# Judge review — 100001621 Emery Farm
Judge agent: 30ed97ee-0195-41e3-abd5-bd66e1e0d86e (separate judge)
Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity is assumptive (145.8 m from NRHP point, merged house+wing footprint); rematch against the full polygon census before trusting this model.
footprintProblem: unsure-match
Chosen footprint is flagged identity_held: a polygon-overlap tie resolved by reasoning, not name/address convergence, so identity scrutiny fails the footprint bar.
As drawn, the 3-bay east facade with center door/hood, 6/6 sash and large central chimney resembles the documented farmhouse.
But the offset southwest wing gets a steep gable instead of its flat-ish metal roof, the north porch on stilts is missing, and rear/west elevations are blank.
Main block (11.3x10 m) is also much deeper than the documented approx. 37x22 ft plus 8 ft rear projection.

## Re-judge after stage 5
Re-judge scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity is still assumptive/identity_held (145.8 m from NRHP point, merged house+wing footprint); rematch against the full polygon census before trusting this model.
footprintProblem: unsure-match
Geometry honesty improved: main block at documented ~37x22 ft with 8 ft rear projection, southwest wing flat-ish metal shed roof replacing steep gable, north porch on stilts, rear/west openings added.
No regularity regression, though the wing remains a large plain mass and the porch protrudes beyond the outline as flagged.
Improvement vs prior 2.60, but footprint/identity scrutiny still fails the bar.
