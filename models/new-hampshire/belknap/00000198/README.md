---
nrhp_ref: 00000198
name: District No. 9 Schoolhouse
state: new-hampshire
county: belknap
city: Gilford
address: 358 Hoyt Rd.
gers_id: 5ea496b2-f856-4ef8-bdbb-fc3de1254c78
overture_version: 4
status: finished
held_reason: null
lon: -71.396392575
lat: 43.529946
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000198.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000198.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000198
sculpt: sculpt.py
anchor:
  lon: -71.396392575
  lat: 43.529946
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b77a4e7a5fd951c045549742d6c3454088f6b1825fd951c052088959d4c34540acd568835dd951c01c51eb47d4c34540a6b9707b5dd951c00f9df930d6c34540b77a4e7a5fd951c045549742d6c34540
  bbox:
  - -71.3964545
  - 43.5299158
  - -71.3963307
  - 43.5299762
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 60b01c62-c3a4-4a2a-ac1c-e7b61e9916c2
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000198 — District No. 9 Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed: 1815/ca.1835 1.5-story side-gable 3x2-bay wood schoolhouse 24.5x22 ft on granite foundation, clapboard, asphalt roof, brick stove chimney off-center east on ridge, boxed eaves/cornice molding, 6/6 sash, small gable entry projection at east end flush with south facade (5-panel door, 3-light transom), shed-roof shed behind entry, gable-end 12-light windows, outhouse separate (not modelled). Photo 1 south/east view confirms.

## Match decision

Assumptive nearest: 5ea496b2 score18.1 dist21.9m area63.2m2, only candidate <=25m; 10.0x6.7m outline = documented 7.5x6.7m main block + east entry/shed projection, size convergence on north side of Hoyt Rd. identity_held.
Chosen GERS `5ea496b2-f856-4ef8-bdbb-fc3de1254c78` v4, score 18.1, dist 21.9 m,
area 63.2 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.396392575, 43.529946000), never the NRHP point
(-71.39606275999995, 43.53000710400005).

## Model / stages / heights

1. Massing rooted in footprint outline on u-axis at 0°.
2. Openings/features per evidence above; unseen elevations follow documented rhythm.
3. Refinement: bands/cornices, chimneys/cupola/porch/steps as documented; lettering not modelled.
5. Stage-5 fix (`rounds/stage-5.gltf` = candidate): elevations regularized to documented 3x2 bays (3 south, 3 north), paired 12-light gable-end windows west and east, brick stove chimney (accent=brick, glass dark), granite foundation band in trim, door lowered so 3-light transom fits entry eave. Identity/footprint still assumptive.

Heights eave 3.2 m / total 5.6 m from nomination form and
photo proportion. Gaps/inference flagged in match decision. Mapillary not used.

## Judge reviews

# Judge review — 00000198 District No. 9 Schoolhouse
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Regularize elevations to documented 3x2 bays and make stove chimney brick, not white accent.
footprintProblem: unsure-match
Side-gable 1.5-story massing, east gable entry and rear shed follow Section 7/photo and footprint size convergence is plausible.
Openings drift: four north windows and only a west gable light break the stated 3x2 rhythm and paired gable-end 12-light pattern.
Boxed eave band and granite foundation band are present, but white chimney contradicts brick stove chimney.
Identity is assumptive nearest at 21.9 m, so footprint fit cannot exceed 3 without independent confirmation.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Confirm assumptive identity/footprint independently; transom and paired gable lights remain small at model scale.
footprintProblem: unsure-match
Stage 5 regularizes south/north elevations to the documented 3-bay rhythm, adds paired gable-end lights, and makes the stove chimney brick; no window-regularity regression vs stage 3. Massing/entry/shed remain convincing, but the 21.9 m assumptive match caps footprint fit at 3. Improvement from prior mean 3.20.
