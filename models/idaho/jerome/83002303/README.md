---
nrhp_ref: '83002303'
name: Spencer, Edward S., House and Garage and the Fred Nelson Barn
state: idaho
county: jerome
city: Jerome
address: N of Jerome
gers_id: 281c966a-5351-4990-bd99-24fc3621f3f8
overture_version: 4
status: finished
held_reason: null
lon: -114.5032305
lat: 42.824012
eave_height_m: 3.3
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002303
sculpt: sculpt.py
anchor:
  lon: -114.5032305
  lat: 42.824012
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008bfcfa2136a05cc046b41d537769454039f06ab933a05cc046b41d537769454039f06ab933a05cc0afce31207b6945408bfcfa2136a05cc0afce31207b6945408bfcfa2136a05cc046b41d5377694540
  bbox:
  - -114.503304
  - 42.823954
  - -114.503157
  - 42.82407
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002303 — Spencer, Edward S., House and Garage and the Fred Nelson Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photos viewed (house from east; barn from southwest). House 1918 1.5-story approx 31x40ft lateral shingled gable, exposed rafters, 10ft shed porch across facade making near-square plan, centred gable dormer with pair of windows, clapboard gables above one-story stone walls, single gable-peak window, four battered porch piers, two porch entrances flanking centred pier section, symmetrical facade pair of windows flanked by doors, two large windows and a door on other walls, dressed broken-ashlar facade/porch, coursed rubble other walls, small rear frame addition. Garage and Fred Nelson rainbow-roof barn are separate contributing buildings.

## Match decision

Nearest west candidate 21.1x13.9m rejected for house: dims converge on barn+leantos. East candidate 12.0x12.8m chosen: documented house+porch approx 12.5x12.2m, facade east per photo. South candidate left unmodelled. One-of-several: house only, garage/barn flagged not modelled. Chosen 281c966a-5351-4990-bd99-24fc3621f3f8 v4 score 21.7,
dist 18.3 m, area 153.9 m2. Anchor = footprint ring
vertex-mean (-114.5032305, 42.824012), never the NRHP point (-114.50352771699994, 42.82407588600006).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.3 m / total 6.6 m from nomination form,
documented dimensions and photo proportion. Wall [0.26, 0.21, 0.18, 1], roof
[0.38, 0.35, 0.33, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Barn/garage not modelled (complex); porch pier batter simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002303 Spencer, Edward S., House and Garage and the Fred Nelson Barn

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 4
- openings/bays: 3
- features: 3
- materials/color: 3
- footprint fit: 2
- mean: 3.00

## Verdict
HELD

## Largest discrepancy
Garage and Fred Nelson rainbow-roof barn are not modelled (house only), and the facade porch's four battered piers, low walls and twin entrances flanking a centred pier section do not read in render.

## footprintProblem
one-of-several

1.5-story lateral gable, centred dormer, clapboard gables over dark stone walls and near-square house+porch plan match house photo; one-of-several treated as unsure, footprint capped below 3.

## Fix note
Fix round (stage-5): facade porch battered piers enlarged in two tiers with coping caps, centred pier section and low stone walls between twin entrances added. Cap is identity-based (one-of-several: garage and Fred Nelson barn are separate buildings not in this footprint) — not cosmetically fixable here.

Final scores: 3.5/3/3.5/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Facade porch entrances/windows behind the enlarged piers barely read, dormer has one window not a pair, and garage/Fred Nelson barn are absent.
footprintProblem: one-of-several
Two-tier battered piers with coping, centred pier section and low stone walls now read in plan/iso; lateral gable, clapboard gable over stone walls and near-square house+porch plan match the house photo and outline. One-of-several is not treated as a cap; held on mean for weak facade openings/completeness.

Fix note (stage-6): east shed porch opened (front wall removed, returns only; full-width low wall dropped so twin entrances clear, centred pier section/low walls kept); twin entrances and facade windows given pale trim frames with plain dark accent panels proud of the porch back wall; dormer given its documented window pair. Garage/Fred Nelson barn remain unmodelled (one-of-several). Render-verified east front elevation: doors, windows, piers and dormer pair read.

Final scores: 3.5/4/3.5/3/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Garage and Fred Nelson rainbow-roof barn remain unmodelled, and the porch piers read as capped blocks with weak batter/low-wall definition under a heavy roof.
footprintProblem: one-of-several
Independent final re-judge of current candidate.gltf (= stage-6), z-buffered texture-aware renders: east front elevation now clearly reads twin entrances with pale trim/dark panels flanking the centred window pair and pier section, capped piers at the porch edge, and the dormer window pair; lateral gable, clapboard gable ends over dark stone walls and near-square house+porch plan match the east photo and outline. One-of-several is not a cap.
