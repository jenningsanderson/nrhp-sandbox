---
nrhp_ref: 80000276
name: New Hampshire Conservatory of Music and the Arts
state: new-hampshire
county: cheshire
city: Winchester
address: Central Sq.
gers_id: 0bbf7240-d1f8-42ab-81d3-add96dd1eabc
overture_version: 2
status: held
lon: -72.382517925
lat: 42.773244525
eave_height_m: 8.0
total_height_m: 23.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000276
sculpt: sculpt.py
anchor:
  lon: -72.382517925
  lat: 42.773244525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005dd9aac9781852c0dfcb33e5f9624540912518737c1852c0a8ac01a5fc624540de770c8f7d1852c0f783cb74f9624540748b0ae6791852c0c362d4b5f66245405dd9aac9781852c0dfcb33e5f9624540
  bbox:
  - -72.3826635
  - 42.773154
  - -72.3823723
  - 42.7733351
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-2): ASSUMPTIVE identity_held: nearest
  candidate score 31.6 dist 8.4m, OSM ''Center Church'' class church, 243.9m2, 20.6x12.2m
  vs nomination 23.1x11.8m - size/orientation/Central Sq convergence; no other candidate
  within 25m except unnamed ML north rejected.... footprint fit 3 (JUDGE, mean 3.40
  HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-2): ASSUMPTIVE identity_held:
    nearest candidate score 31.6 dist 8.4m, OSM ''Center Church'' class church, 243.9m2,
    20.6x12.2m vs nomination 23.1x11.8m - size/orientation/Central Sq convergence;
    no other candidate within 25m except unnamed ML north rejected.... footprint fit
    3 (JUDGE, mean 3.40 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000276 — New Hampshire Conservatory of Music and the Arts

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1912 Colonial Revival red brick on concrete foundation, 75ft8in long x 38ft8in wide, auditorium with balcony/stage, steeple 76ft high with 1000lb bell and four-face town clock; front facade four pilasters with Scamozzi capitals supporting pediment with modillions; stained-glass windows, six large windows either side of platform, two either side of gallery. Photo p1 viewed (clock tower/pediment, lower part truncated in extraction).

## Match decision

ASSUMPTIVE identity_held: nearest candidate score 31.6 dist 8.4m, OSM 'Center Church' class church, 243.9m2, 20.6x12.2m vs nomination 23.1x11.8m - size/orientation/Central Sq convergence; no other candidate within 25m except unnamed ML north rejected. Front/tower end inferred NW. Chosen GERS `0bbf7240-d1f8-42ab-81d3-add96dd1eabc` v2, score 31.6,
dist 8.4 m, area 243.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.382517925, 42.773244525), never the NRHP point
(-72.38255205499996, 42.77340429900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof and documented wings/extensions
   (u axis -26.7°; see sculpt.py `massing()`).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (`openings()`).
3. Refinement: bands/cornices, chimneys, porch/tower/bays, steps as documented
   (`refinement()`); lettering not modelled.
5. Stage-5 fix (judge 3/3/3/4/3, HELD): steeple made slender — clock stage narrowed 3.0->2.6m and raised, belfry 2.5->2.1m, spire base 3.5->2.3m wide over taller run to unchanged 76ft total; wide entry platform + broader steps added per photo.

Heights eave 8.0 m / total 23.2 m from nomination
form/dimensions and photo proportion. Unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000276 New Hampshire Conservatory of Music and the Arts
Judge agent: separate judge 081919be-7838-4171-9346-30474e2cf715
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Make steeple slender: modelled spire is a short wide pyramid vs the tall narrow 76 ft steeple in the photo.
footprintProblem: unsure-match
Red-brick Colonial Revival auditorium block, four front pilasters with modillioned pediment, six large arched side windows, clock stage and louvered belfry match Section 7/photo.
Front door/windows and rear openings are invented; wide entry steps/platform in photo are minimal.
Steeple stages are compressed and spire is stubby, weakening the silhouette despite correct total height.
Assumptive match to OSM Center Church footprint: size/orientation/Central Square converge and model fills outline, but identity/front end remain unverified.

## Re-judge after stage 5
Re-judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Verify assumptive Center Church identity/front end and evidence the invented front/rear openings; add spire finial/cross.
footprintProblem: unsure-match
Narrowed clock stage/belfry and 2.3 m spire base over a taller run restore the slender 76 ft silhouette, and the wide entry platform/steps match the photo; no regression vs stage 3.
Improvement from prior 3.20, but invented openings and unsure match keep it HELD.
