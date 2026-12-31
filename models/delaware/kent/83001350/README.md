---
nrhp_ref: '83001350'
name: Poinsett House
state: delaware
county: kent
city: Kenton
address: DE 6
gers_id: cac535b7-d273-4eb0-8e32-76e08403e323
overture_version: 1
status: held
lon: -75.74245592222222
lat: 39.26313764444445
eave_height_m: 5.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001350
anchor:
  lon: -75.74245592222222
  lat: 39.26313764444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cd1e680586ef52c05f7935e5afa1434068b51bd885ef52c09c5bd71eaca143409a1ab2cb81ef52c001214894aca143408e10d4df81ef52c0ee0b433faea1434022c7d63384ef52c0d76d50fbada14340b081be3e84ef52c0247b29e1aea14340f8ff71c284ef52c0ad0210d2aea14340a41820d184ef52c035289a07b0a14340cd1e680586ef52c05f7935e5afa14340
  bbox:
  - -75.742555
  - 39.2630652
  - -75.7422971
  - 39.2631845
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 749825ef-c987-4d77-a77d-c163a3a2b46b
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001350 — Poinsett House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1315: mid-18th-c. tenant house, "original core is a 2-bay, one-room-plan brick house, 20 feet by 18 feet", Flemish-bond facade; early-19th-c. log wings west: 24x16 ft and 18x16 ft, asbestos-shingle covered; house faces south; front porch Greek Revival, screened-in; rear porch replaced by 1-story shed wing; west chimney removed. Photo p.1 view from South: white-shingled 2-story log wings left, screened porch and taller brick core right, metal roofs. Photo p.2 view from North: brick rear wall 2 windows below, 1 above, cellar bulkhead.

MATCH: Top candidate chosen: exact name "Poinsett House", polygon-overlap 1.00, score 64.1, dist 30.9 m, area 174.7 m2. L footprint = south row (brick east + log wings west, lengths match 20+24+18 ft) plus north-west rear shed extension.

Identity confidence: confident (exact name; segment lengths match text). Chosen GERS cac535b7-d273-4eb0-8e32-76e08403e323 v1,
score 64.1, dist 30.9 m, area 174.7 m2,
Overture height None, sources ['OpenStreetMap'], name 'Poinsett House',
evidence ['polygon-overlap 1.00 of footprint', "name-sim 1.00 'Poinsett House'"]. NRHP point [-75.74252015511111, 39.26278642980408] (never the anchor).
Anchor = footprint ring vertex-mean (-75.74245592222222, 39.26313764444445), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/chimneys/porches as documented.

Heights: eave 5.4 m, total 8.6 m. Log-wing eave 5.0 m, brick core eave 5.8/ridge 8.0 m, chimney 8.6 m from Photos pp.1-2 proportions; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Footprint problem: north-west L extension height/form inferred (rear shed wing); brick core modelled in pale wall palette of wings, texture clapboard overall.

## Stage 5 fix (KF9, after HELD judge KJ8)
Brick core now rendered in brick-red accent slot with brick texture (WALL/ACCENT
0.52,0.30,0.24) against pale trim-slot white asbestos-shingle log wings/rear shed;
windows moved to dark roof slot — core-vs-wings identity restored in flat render.
Log-wing south front corrected to photo rhythm: 4 regular upper / 3 lower windows
(4th lower bay behind screened porch), was 5+5. Base slab split to L plan, notch
left open. Render checked: red core + chimneys vs cream wings, porch/rail intact.

## Judge reviews

Final scores: 3.5/3.0/3.5/2.5/3.0 = 3.1
Verdict: HELD
Largest discrepancy: Flemish-bond brick core rendered in same pale clapboard palette as white asbestos-shingle log wings, losing core-vs-wings identity.
footprintProblem: too-big

Judge KJ8, separate critical judge, did not sculpt. Rendered candidate.gltf and compared with cache-K7 nomination text/photos (south and north views).
Identity: confident (exact name Poinsett House, polygon overlap 1.00; 20ft brick + 24ft + 18ft log segments match L footprint).
Massing/roof 3.5: long south row, taller east brick core, rear shed wing. Openings 3.0: brick 2-bay and north 2-below/1-above honoured, but log-wing south bays over-regularised (model 5+5 vs photo 4 upper/3 lower). Features 3.5: screened porch approximated with columns/rail, chimneys, cellar bulkhead. Materials 2.5: brick/shingle contrast absent, overall clapboard. Footprint 3.0: L match good but base slab fills notch and porch extends beyond outline.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Screened front porch is still modelled as open columns and rail with no screen panels, and it projects beyond the footprint's south edge.
footprintProblem: too-big
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Candidate verified identical to rounds/stage-5.gltf and rendered fresh; compared with cache-K7 nomination text/photos (south and north views) and stage-3 render. Stage-5 fix addressed the prior largest discrepancy: brick core now reads brick-red (accent slot, brick wall texture mean RGB ~127,73,60) against cream asbestos-shingle log wings, restoring core-vs-wings identity; log-wing south rhythm corrected to regular 4 upper/3 lower, brick 2-bay and north 2-below/1-above retained; base slab split to the L plan with notch open. Massing/roof 3.5 (long south row, taller east core, rear shed wing; roofs somewhat steep vs shallow metal roofs in photo), openings 3.5, features 3.5 (porch form, chimneys, cellar bulkhead; screening absent), materials 3.5, footprint 3.0 (L volumes fit, porch overshoots outline, rear shed form inferred). Regression: no added complexity without evidence, windows regular, silhouette unchanged in kind. Identity: confident (exact name, polygon overlap 1.00, 20+24+18 ft segments match).
