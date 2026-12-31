---
nrhp_ref: '87001412'
name: Grand Canyon Park Operations Building
state: arizona
county: coconino
city: Grand Canyon National Park
address: Off West Rim Dr.
gers_id: 257e62b5-b9f9-4a02-9f78-6363306d1245
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.13804502
lat: 36.05516643
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001412.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001412.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001412
sculpt: sculpt.py
anchor:
  lon: -112.13804502
  lat: 36.05516643
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000064a7c41ad3085cc0889e94490d0742405292bfc5d4085cc02b97d75b140742405cd54801d8085cc0af95d05d12074240fda19927d7085cc0bd21e8c30e0742404b2b7414d6085cc02e4d5b6d0f074240f213bd42d5085cc07dc800f50b07424064a7c41ad3085cc0889e94490d074240
  bbox:
  - -112.1381839
  - 36.0550524
  - -112.1378848
  - 36.0553088
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001412 — Grand Canyon Park Operations Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix candidate awaiting independent re-judge (see JUDGE.md for stage-3 scores/verdict).

## Evidence (text+photos)

Section 7 + photo viewed: Park Operations Building 1929, 2-story stone+wood-frame rustic, coursed rubble masonry to sill + battered corner piers with peeled-log corner posts, horizontal siding 1st / vertical 2nd, 1938 north addition, central gable E-W intersecting south wing gable N-S (cross-gable, not collapsed), wood shingles, exaggerated eaves axe-cut brackets/outlookers, central entrance stone piers + paired casements, stone steps, central chimney.

## Match decision

Chosen GERS `257e62b5-b9f9-4a02-9f78-6363306d1245` v2, score 15.8, dist 24.2 m,
area 405.9 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name Ranger Office.
Rejected nearest 82.4 m2 at 7.6 m (small outbuilding, cannot be 2-story HQ with wings); chose 'Ranger Office' 405.9 m2 at 24.2 m, L footprint 25.6x19.0 m, name+size convergence, assumptive <=25 m.
Identity: identity_held: assumptive Ranger Office footprint, nearest rejected.
Anchor = footprint ring vertex-mean (-112.13804502, 36.05516643), never the NRHP point
(-112.13763185899995, 36.055017613000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 111.01°,
   u -12.7..12.9 m, v -10.6..8.4 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.
5. Fix round (judge largest discrepancy): massive battered stepped stone corner+entrance piers (to 3.4 m) with triple peeled-log posts, log beam + Ranger Office sign band, paired casements, horizontal/vertical siding material change; identity cap unchanged.
   Regression vs stage-3 render-checked; no irregular/overlapping openings added.

Palette wall [0.48, 0.38, 0.28, 1] / roof [0.35, 0.28, 0.2, 1] / accent [0.38, 0.34, 0.3, 1], texture clapboard —
from evidence materials, not generic tan. Heights eave 6.4 m / total
9.2 m. Central eave 6.4/total 9.2 m two-story + photo; Overture 6.04 m near eave.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 87001412 Grand Canyon Park Operations Building

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 3/3/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: massive battered stone corner/entrance piers and Ranger Office front are undersized/absent, and identity is assumptive (chosen Ranger Office footprint 24.2 m away, score 15.8, nearest rejected)
footprintProblem: wrong-building

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Section 7 + photos: 2-story rustic stone/wood-frame headquarters, coursed rubble to sill, battered corner piers each supporting peeled-log posts, horizontal siding below/vertical above, cross-gables, exaggerated eaves with axe-cut brackets, central entrance between stone piers with paired casements, stone steps, central chimney, Ranger Office sign in photo. Cross-gable legs, sill band, brackets, steps and chimney are present, but blocks read as plain boxes, piers are token boxes, single thin log posts replace triple logs, siding change and sign are missing.

Regression/detail: openings regular; chimney present, signage missing rather than invented. Identity cap applied; front-pier scale is the largest visual error.

## Re-judge after stage-5 fix - 87001412

Separate critical re-judge (not the sculptor/fixer), tranche az6-2. Rendered candidate.gltf (byte-identical to rounds/stage-5.gltf) and rounds/stage-3.gltf, compared against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.

Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity remains assumptive: chosen 'Ranger Office' footprint 24.2 m away (score 15.8) with nearest rejected, so this may not be the Park Operations Building footprint
footprintProblem: wrong-building

Stage-5 addresses the visual defect: massive battered stepped stone corner and entrance piers to 3.4 m now support triple peeled-log posts with log beam, Ranger Office sign band (no fake lettering), paired casements, stone steps, central chimney, and the documented horizontal-below/vertical-above siding material change. Cross-gable legs, coursed-rubble sill band and axe-cut eave brackets match Section 7 and the northwest photo far better than stage-3 token piers.

Regression/detail: openings regular vs stage-3, no overlapping complexity; chimney and signage band present, no dormers invented. Held solely on the unchanged identity cap: footprint fit stays below 3.
