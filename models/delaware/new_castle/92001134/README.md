---
nrhp_ref: '92001134'
name: Mount Pleasant
state: delaware
county: new_castle
city: Smyrna
address: Sunnyside Rd. (Rt. 90), Duck Creek Hundred
gers_id: 606e3d80-0b50-410c-aa5a-bc8b70ad90f4
overture_version: 2
status: finished
lon: -75.60747492857142
lat: 39.27723782857142
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001134.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001134.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001134
anchor:
  lon: -75.60747492857142
  lat: 39.27723782857142
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000098ce9893e1e652c048252b757fa3434092f41f88e2e652c060110d9c7da34340f8c264aae0e652c07f78a74c7ba34340c295fd04e1e652c0fd0f559d7aa343407c760a03e0e652c07aefb95d79a34340b87deab3dee652c0e46b2ae67ba3434098ce9893e1e652c048252b757fa34340
  bbox:
  - -75.6075764
  - 39.2771413
  - -75.6073427
  - 39.2773272
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001134 — Mount Pleasant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Built circa 1810, 'two-story, five-bay, gable-roofed brick building with an interior brick chimney stack at either gable end. A one-story, gable-roofed brick kitchen wing abuts the east wall. The house faces north'; 43' x 25' central-passage, whitewashed Flemish-bond front, four-course belt course and watertable, modern one-story gable-roofed open porch at front entry (Sec.7 + cont. p.2). Photo p.1 looking south: 5-bay whitewashed front, belt course, gabled entry porch, lower wing to the east (left) with two front windows. Barn/smokehouse contributing but separate, not modelled.

## Match decision

Top candidate exact name 'Mount Pleasant', score 47.5, dist 17.5 m, 175.5 m2. Footprint decomposes in frame u=-38.5deg (SE) as main u-9.11..3.42 x v-2.59..5.43 (12.5x8.0 m, vs text 13.1x7.6 m) plus east wing u3.42..10.24 extending rearward to v-5.55; wing modelled in two lower gabled volumes (front/rear) to fill footprint without exceeding photo wing ridge. Identity confident. Chosen GERS 606e3d80-0b50-410c-aa5a-bc8b70ad90f4 v2,
score 47.5, dist 17.5 m, area 175.5 m2,
Overture name 'Mount Pleasant', height 4.791316986083984, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['dist 17.5m', "name-sim 1.00 'Mount Pleasant'"]. NRHP point [-75.60714708699999, 39.27725932000004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.60747492857142, 39.27723782857142), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands and
   documented features; lettering not modelled.

Heights: eave 6.2 m, total 9.6 m. Main eave 6.2 m, ridge 8.7 m, chimney tops 9.6 m from two-story proportions in Photo p.1; Overture height 4.79 m is below eave, not used.
Uncertainties: Wing rearward extension is footprint-only (not visible in Photo p.1); split into a lower rear volume and flagged. Rear/gable fenestration follows documented 5-bay rhythm, inferred. Nomination says Kent County; filed under new_castle per assignment/match record.

## Judge reviews

# Judge NJ31 — 92001134 Mount Pleasant (separate critical judge, did not sculpt)
Final scores: 3.5/4.0/3.5/4.0/3.0 = 3.6
Verdict: PASS
Largest discrepancy: East kitchen wing is split into two stacked gabled volumes to fill a rearward footprint extension not evidenced in Photo p.1, giving a double-gable wing silhouette.
footprintProblem: too-big
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Massing 3.5 — two-story five-bay gabled main block (12.5x8.0 m vs text 43x25 ft) with lower east wing and end chimneys is right; wing treatment above is the defect. Openings 4.0 — regular five-bay front/rear rhythm, central doors, two wing front windows per photo; gable fenestration inferred. Features 3.5 — gabled entry porch, belt course, watertable, cornice and interior end stacks present. Materials 4.0 — whitewashed-brick palette/texture with dark roof matches photo. Footprint 3.0 — exact-name outline roots main block well, but wing depth is footprint-only/oversize. Regularity/silhouette: facade regular; wing silhouette is the regression risk.
Identity: Confident — exact Overture name 'Mount Pleasant', form/bays/wing/porch converge with nomination; Kent County nomination filed under new_castle per assignment.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
