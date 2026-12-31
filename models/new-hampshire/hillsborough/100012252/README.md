---
nrhp_ref: 100012252
name: Kalil House
state: new-hampshire
county: hillsborough
city: Manchester
address: 117 Heather Street
gers_id: 21aeb13b-b9db-403e-b605-f42c17fb1411
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.46534803125
lat: 43.02145836875
eave_height_m: 3.4
total_height_m: 3.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012252
sculpt: sculpt.py
anchor:
  lon: -71.46534803125
  lat: 43.02145836875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000003c2872d2c5dd51c06e652e15c082454089d92670c6dd51c02c144438c18245404c457419c8dd51c00f49884dbf824540105839b4c8dd51c0507a956bc0824540e793707cc8dd51c0141a2dacc082454028ae7488c9dd51c0ae62f19bc282454075bb4d6ecadd51c0f6e6dc92c1824540b7c71c15c9dd51c05de6cf12bf824540b7966eb7c9dd51c0b603bf57be8245402eb3637ec9dd51c075b80ceebd8245402205aadac9dd51c09fad8383bd8245402e88ed93c8dd51c0711bb226bb8245407682a21ec7dd51c046c4ded5bc8245407007ea94c7dd51c00417d0b0bd82454000694991c6dd51c0270120ddbe824540b8b9e7afc6dd51c01b255415bf8245403c2872d2c5dd51c06e652e15c0824540
  bbox:
  - -71.4654804
  - 43.0213364
  - -71.4651991
  - 43.021564
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012252 — Kalil House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Not digitized at NPS (placeholder PNG); no Mapillary pano. Web/Currier/NH DHR: Frank Lloyd Wright 1955-57 Usonian Automatic, single-story modular concrete textile blocks (2580), L-shaped plan, flat roof deep overhangs, rows of rectangular window openings between blocks, Cherokee-red slab, carport + small guest/storage house (separate footprint, not modelled).

## Match decision

confident point-in-footprint: score90 dist0 area228.9 L-shaped outline modelled as prism; REJECTED a7a70cc5 36.5m2 guest house 24.8m as primary. Anchor = footprint ring vertex-mean (-71.46534803125, 43.02145836875), never the NRHP point [-71.46536118599994, 43.02143712900005].
Primary GERS `21aeb13b-b9db-403e-b605-f42c17fb1411` v2, score 90.0, dist 0.0 m, area 228.9 m².

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/tower/roof form per evidence (u at 38°).
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/spire detail as documented; lettering not modelled.

Heights eave 3.4 m / total 3.7 m from story count and photo proportion.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.
5. Stage-5 fix (judge HELD 2.80): floating bbox band frame removed; flat roof rebuilt as a uniform 0.9m miter-offset overhang following the L outline with Cherokee-red fascia and slab edge following the outline, textile-block coursing strips, and rows of rectangular openings between blocks on the long edges; carport made flush with the east edge at main-roof height. Regression/detail check: render viewed, no floating frame, opening rows regular. Awaiting re-judge.

## Judge reviews

# Judge review — 100012252 Kalil House
Judge agent: 99c0f58b-31e5-4407-a48d-296bf80c8941
Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Remove the floating rectangular bbox band frame and rebuild the flat roof as a uniform deep overhang following the L outline.
footprintProblem: none
L-shaped prism correctly uses the confident point-in-footprint outline and single-storey height.
Roof prism scaled 1.05 about origin gives asymmetric, excessive overhang; accent band around the whole bounding box renders as a floating wire frame, a clear regression.
Uniform small windows on alternate edges do not capture rows of rectangular openings between textile blocks; block patterning is absent.
Carport slab/columns at east are asserted without evidence in the sources read; guest house correctly omitted as separate footprint.
Concrete-block tan and Cherokee-red accent are directionally right but slab/block texture is not legible.

## Re-judge after stage 5
Re-judge scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Model the textile-block perforated pattern itself; horizontal coursing strips alone do not read as Usonian Automatic blocks between the opening rows.
footprintProblem: none
Improvement vs prior 2.80: floating rectangular bbox band frame removed, flat roof rebuilt as a uniform 0.9 m miter-offset overhang following the L outline with Cherokee-red fascia/slab edge, opening rows on the long edges, carport flush at main-roof height.
Regression check vs stage 3: clear regression fixed with no new floating geometry; opening rows regular, single-story L prism and confident footprint retained.
Held just below 3.5 on features/materials legibility.
