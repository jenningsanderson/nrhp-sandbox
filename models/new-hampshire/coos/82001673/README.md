---
nrhp_ref: 82001673
name: Tip-Top House
state: new-hampshire
county: coos
city: Sargent's Purchase
address: Mt. Washington State Park
gers_id: c0cf4fb4-0367-4d3f-9f5a-a048b47bf3c6
overture_version: 1
status: finished
lon: -71.303569
lat: 44.27044644
eave_height_m: 2.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001673.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001673.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001673
sculpt: sculpt.py
anchor:
  lon: -71.303569
  lat: 44.27044644
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000008786c5a86bd351c0637a67599c22464086048c2e6fd351c07143424aa22246404914b58f70d351c0c619c39ca02246404b96ee096dd351c04c10bfac9a224640c9a365ee6bd351c0aae4ad049c2246408786c5a86bd351c0637a67599c224640
  bbox:
  - -71.3037452
  - 44.2703453
  - -71.303446
  - 44.2705777
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 62cf5d5f-4370-4086-85ad-2a82b2210c73
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001673 — Tip-Top House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (finalize sets); awaiting independent judge. No judge scores claimed.
Identity: confident.

## Evidence (Section 7 read; Photos PDF viewed)

Tip-Top House 1853/1861: 1.5-story 84x28ft rectangular rough native stone+wood-frame, 6ft battered fieldstone rubble walls deeply recessed joints, sharply pitched wood-shingle gable ridge E-W, south slope 8 diamond skylights, north slope 2 skylights + long wood-shingle shed dormer 8 6-light sash + small brick chimney 1/3 from west, south wall 5 squarish small-pane windows, north 4+2 infilled, west wood-shingle gable end door near south corner + upper centered door-like opening flanked east by window. West/north photo viewed.

## Match decision

Top c0cf4fb4 score41.2 dist23.8m area233.6 name-sim 1.00 'Tip Top House', 26.4x8.8m = 84x28ft nomination. REJECT 4930090a Sherman Adams Summit Building 1579.6m2 dist4.2m (wrong identity, modern summit building). Confident.
Chosen GERS `c0cf4fb4-0367-4d3f-9f5a-a048b47bf3c6` v1, score 41.2, dist 23.8 m,
area 233.6 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-71.303569000, 44.270446440), never the NRHP point
(-71.30344425499999, 44.27072441100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -49°,
   26.5×9.0 m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/pinnacles as
   documented; lettering not modelled.

5. Fix round stage-5 (judge 3.20, shifted ~2.6 m along u / dormer slab): whole model re-centred on the footprint (25.6x8.5 m nomination plan centred at u=-2.65, v=-0.5, inside the -15.9..10.6 / -5..4 outline). North shed dormer slimmed — shorter, lower body, thinner shed roof, eight smaller regular 6-light sash. Eight south skylights rebuilt as flush diamond panes lying in the roof slope with cross mullions (were red-brown boxes), plus the two documented north-slope skylights flanking the dormer. Battered base given a second stepped band. Regression check: five south / four north window counts and west door/upper opening retained at corrected positions.

Heights eave 2.4 m / total 6.8 m from nomination form and
photo proportion (see sculpt.py docstring). Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001673 Tip-Top House
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Model is shifted ~2.6m along u from the footprint and north dormer is an oversize slab; re-centre on footprint and slim the dormer.
footprintProblem: none

Exact-name 26.4x8.8m candidate matches 84x28ft nomination and the summit building was rightly rejected.
Low battered stone walls, sharply pitched shingle gable, west door/upper opening and chimney match the photo.
Five south and four north windows plus eight dormer sash are correct counts, but dormer body/roof dominate the north slope.
Eight south skylights are red-brown boxes, not diamond skylights flush in the slope; stone/shingle palette otherwise right.

## Re-judge after stage 5
Re-judge scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: North dormer body still reads as a pale slab on the slope and stone/shingle materials are flat colour; shingle the dormer and texture battered stone.
footprintProblem: none
Model re-centred on the exact-name footprint at nomination 84x28ft plan, dormer slimmed with eight smaller regular sash, and eight south skylights are now flush diamond panes (plus two north) instead of red-brown boxes.
Five south / four north windows and west openings retained; no regularity regression.
Improvement vs prior mean 3.20 (+0.40); pass bar met.
