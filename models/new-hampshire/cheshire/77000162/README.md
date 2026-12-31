---
nrhp_ref: 77000162
name: Third Fitzwilliam Meetinghouse
state: new-hampshire
county: cheshire
city: Fitzwilliam
address: Village Green
gers_id: 75ec1408-37cb-47f8-a750-35e83af2a501
overture_version: 1
status: finished
lon: -72.1446025
lat: 42.7794828
eave_height_m: 9.1
total_height_m: 30.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000162
sculpt: sculpt.py
anchor:
  lon: -72.1446025
  lat: 42.7794828
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007bff7ae03e0952c0cf96bdb6c8634540a26c8088430952c0a5e9fd90c863454043363575430952c096349078c36345401bc92fcd3e0952c0c0e14f9ec36345407bff7ae03e0952c0cf96bdb6c8634540
  bbox:
  - -72.1447469
  - 42.7794028
  - -72.1444581
  - 42.7795628
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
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

# 77000162 — Third Fitzwilliam Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1817 white clapboard meetinghouse/town hall 58x66ft, 30ft posts, west open porch 6ft deep 40ft across granite floor double steps, double pediment, Ionic pilasters/coupled columns, Palladian center 2nd floor flanked 12/12, 3 doors under porch, 4-stage tower: clock stage corner Gothic spires, arched belfry balustrade, octagonal stage, spire+weathervane. Photo viewed SW.

## Match decision

CONFIDENT: 75ec1408 named 'Fitzwilliam Town Hall' 393.3m2 score34.2 dist20.5m, 17.2x23.4m vs 58x66ft+porch. Rejected nearer ML fragments 6f6f92c9/4a1b534c (54/73m2, inside/adjacent) and 05539e91 Fitzwilliam Library.
Chosen GERS `75ec1408-37cb-47f8-a750-35e83af2a501` v1, score 34.2, dist 20.5 m,
area 393.3 m², name Fitzwilliam Town Hall, sources ['OpenStreetMap'].
Anchor = footprint ring vertex-mean (-72.1446025, 42.7794828), never the NRHP point
(-72.14423009599994, 42.77963813000008).

## Model / stages / heights

1. Massing: footprint-rooted main block/roof form per nomination (u at 91°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: cornices/bands, chimneys, porch/columns/steps, cupola/tower as documented.
5. Stage-5 fix (judge 3/2/3/4/4, HELD): openings corrected to documented counts — eight windows per side row x two rows (was five), four per rear level x two levels (was blank rear), regular rhythm kept. Tower given second octagonal stage with cap ring and slender spire, clock-stage balustrade added, porch shallowed toward documented 6ft depth (columns/entablature/steps moved).

Heights eave 9.1 m / total 30.0 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm; gaps flagged
in match decision. Mapillary not used — NPS text/photos were sufficient
(Hutchinson photos are in its Text PDF; its Photos PDF is not digitized).

## Judge reviews

# Judge review — 77000162 Third Fitzwilliam Meetinghouse
Judge agent: separate judge 081919be-7838-4171-9346-30474e2cf715
Final scores: 3/2/3/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Fix openings: side elevations need two rows of eight windows and rear four per level (model has five per side row, none rear).
footprintProblem: none
58x66 ft white clapboard block, west porch with double pediment, three doors, Palladian centre window and ~30 m tower match the nomination in outline and footprint bbox exactly.
Fenestration is materially wrong: documented eight 12/12 per side row and four per rear level vs five modelled per side and blank rear.
Tower has clock stage with Gothic corner spires, arched belfry and octagonal stage, but one of the two octagonal stages, balustrades/urns and Ionic pilasters/coupled columns are missing; porch is too deep.
Palette correct; silhouette recognisable but openings/tower-stage errors hold it.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Tower octagonal stages are plain (no arched openings/panels, urns or upper balustrades) and porch detail is simplified.
footprintProblem: none
Documented eight windows per side row x2 and four per rear level x2 are now modelled in regular rhythm, second octagonal stage and clock-stage balustrade added, porch shallowed toward 6 ft.
Clear improvement from prior 3.20 to PASS; no regression vs stage 3.
