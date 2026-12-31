---
nrhp_ref: 85001323
name: Welcome Acres
state: new-hampshire
county: sullivan
city: Goshen
address: NH 10
gers_id: 0c5ec19d-9b26-4d21-a9ec-a7fa36dbf7a1
overture_version: 2
status: finished
lon: -72.1533342
lat: 43.3044368
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001323
sculpt: sculpt.py
anchor:
  lon: -72.1533342
  lat: 43.3044368
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ad2e4c4bd10952c0e5d022dbf9a645401de4f560d20952c0c9d754ccf7a645401ebc1bb0d00952c029e6c52ef6a64540f5b23742d00952c0ff4c73e1f6a645401f076f59cf0952c0caaf7a1bf6a6454013bb1171ce0952c0bdfb8804f8a64540070abc93cf0952c0e6bcb502f9a64540cba953d4cf0952c03f08b76bf8a64540ad2e4c4bd10952c0e5d022dbf9a64540
  bbox:
  - -72.1534655
  - 43.3043856
  - -72.1532252
  - 43.3045
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 91b43ba4-17e2-4eb4-9131-0676409844f7
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001323 — Welcome Acres

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1835 only 2.5-story Goshen plank house, 30x25ft 5x2 bays, clapboard, brick foundation cement-faced front, asphalt gable, central brick chimney corbelled cap, central entry triangular pediment, front 6/6, gable-end 2/2; south ell 22x18ft recessed 13ft from front. Barn across NH10 west. Photo: tall main, lower ell right/south, shutters, porch steps at ell junction.

## Match decision

Chosen 0c5ec19d score38.9 dist1.1m area130.7m2 east of NH10 (house side); rejected 39aa94c0 score35.3 dist4.7m 195.5m2 west = barn across road per nomination. Margin small so identity_held assumptive despite top score.
Anchor = footprint ring vertex-mean (-72.1533342, 43.3044368), never the NRHP point [-72.15336536099994, 43.30449576800004].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs per nomination dimensions, u at 50.0°.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: chimneys, bands, steps, dormers/porch/tower detail as documented; lettering not modelled.
5. Fix round (stage-5, awaiting re-judge): triangular entry pediment formed on pilasters/entablature (was slab); ell-junction porch given deck, steps and brackets; regular front shutters both floors; gable-end windows narrowed for 2/2 vs front 6/6 legibility.

Heights eave 7.2 m / total 10.0 m (2.5-story eave/ridge from photo + 25ft depth). Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.
6. Fix (stage-6, re-judge HELD 3.40): rear elevations given documented rhythm — exposed main rear mirrors front 6/6 bays with shutters both floors (ell covers east part), ell side windows added; pediment/porch/shutters kept regular. Identity margin vs barn across NH 10 remains small/assumptive, noted honestly.

## Judge reviews

# Judge review — 85001323 Welcome Acres
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Form the triangular entry pediment and ell-junction porch steps as in photo; pediment is currently a slab.
footprintProblem: unsure-match

Only 2.5-storey Goshen plank house: tall 5-bay main, central chimney, recessed south ell and shutters match photo.
Main dimensions close to 30x25 ft; ell lower with its own gable and door.
Entry pediment/porch detail simplified; gable-end 2/2 vs front 6/6 not legible.
East-of-road footprint vs barn across NH 10 is the right call; small margin keeps identity assumptive.

## Re-judge after stage 5
Re-judge scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Rear elevations are largely blank and identity margin remains small; add documented-rhythm rear openings.
footprintProblem: unsure-match
Independent re-judge: triangular pediment on pilasters/entablature, ell-junction porch deck/steps/brackets, regular shutters and narrower gable-end windows all improve on stage 3.
Tall 2.5-storey main, central chimney and recessed ell match the photo, but the blank rear wall is a clear openings gap in the render.
Mean improves 3.20 -> 3.40, below the pass bar.

## Re-judge after stage 6
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Identity margin vs barn across NH 10 remains small/assumptive, though east-of-road choice is the documented one.
footprintProblem: unsure-match
Independent re-judge: candidate==stage-6 verified; exposed main rear now mirrors front 6/6 bays with shutters on both floors (ell covers east part) and ell side windows added, fixing the blank rear.
Triangular pediment, ell-junction porch, central chimney and regular shutter/window rhythm retained, no regression vs stage 3. Mean improves 3.40->3.60 and meets pass bar.
