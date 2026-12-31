---
nrhp_ref: '83002358'
name: Bate, S. A., Barn and Chicken House
state: idaho
county: lincoln
city: Dietrich
address: SE of Dietrich
gers_id: ac516975-6c58-4147-b60a-4ce0d214bd39
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.2547895
lat: 42.88468425
eave_height_m: 3.1
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002358.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002358.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002358
sculpt: sculpt.py
anchor:
  lon: -114.2547895
  lat: 42.88468425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b997eab850905cc099a5f8533e714540cbd4c9be50905cc03414d2753c714540e55652384c905cc0b263c8563c714540d31973324c905cc016f5ee343e714540b997eab850905cc099a5f8533e714540
  bbox:
  - -114.2549283
  - 42.8846539
  - -114.2546507
  - 42.8847146
footprint_problem: one-of-several
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002358 — Bate, S. A., Barn and Chicken House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + barn photo viewed: property is lava-rock barn (approx 63x43 ft, high gambrel roof, shiplap gables over 8 ft stone walls, ventilators) AND chicken house (approx 28x64 ft, half-monitor shingled roof, frame clerestory front with openings for eighteen windows, ten window openings in lower front stone wall, both banks facing south, hinged door beneath each lower window, plain sliding double doors in end walls - bracing not modelled, no rear openings). Modelled building is the chicken house.

## Match decision

Chosen GERS ac516975-6c58-4147-b60a-4ce0d214bd39 v4, score 36.8, dist 3.2 m, area 142.0 m2, Overture 2026-12-16.0. Score 36.8, dist 3.2 m; long narrow 22.6x6.3 m / 142 m2 outline converges with chicken house (19.5x8.5 m) not the barn; second candidate 861d4f0a (142 m2, 12x13.3 m, dist 18.6 m) rejected as too small/square for 63x43 ft barn. One-of-several: barn has no defensible footprint and is not modelled.
Anchor = footprint ring vertex-mean (-114.2547895, 42.88468425), never the NRHP point
(-114.25477434499999, 42.88474185300004).
Footprint problem: one-of-several.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 3.1 m / total 5.2 m from nomination form,
documented dimensions and photo proportion.
Wall [0.28, 0.24, 0.2, 1], roof [0.4, 0.36, 0.31, 1], accent [0.08, 0.11, 0.14, 1], texture stone.
Gaps: Chicken-house identity by long-narrow convergence; clerestory modelled as 9 plain pairs = 18 openings.

## Stage 5 fix (2026-12-31, after HELD stage-3 judge 3/4/3/3/2 = 3.00)

Chicken house corrected to documented 64 x 28 ft (19.6 x 8.4 m, was too long/narrow); bay posts frame the ten lower openings, hinged doors and eighteen clerestory openings; continuous half-monitor roof planes. One-of-several: gambrel barn remains unmodelled - no defensible barn footprint (second candidate too small/square for 63 x 43 ft), so no invented/merged barn mass added.
footprintProblem: one-of-several. Candidate equals `rounds/stage-5.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Stage 6 targeted fix (2026-12-31, after independent re-judge)

Roof-end open gaps/fins closed: closed half-monitor end-profile panels both ends and custom shed roof planes (helper end-triangles made fins on the descending rear slope). Plain sliding double doors with centre stile and rail now visible in both end walls (E/W inward-offset fix, proud openings). Ten lower + eighteen clerestory plain openings retained; rear remains opening-free per nomination, with stone course lines. Gambrel barn stays unmodelled -- no defensible footprint. Render-verified 4 azimuths z-buffered: no end gaps/fins, sliding doors visible. footprintProblem: one-of-several.
Candidate equals `rounds/stage-6.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Judge reviews

Judged: rounds/stage-3.gltf (independent judge, 4 rotations vs nomination text/photos)
Scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Gambrel-roofed barn is unmodelled and the chicken house is too long/narrow versus 28x64 ft
footprintProblem: one-of-several
Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Gambrel barn is unmodelled and chicken-house roof ends have open triangular gaps/fins with blank end walls (no sliding doors)
footprintProblem: one-of-several
Final scores: 3/4/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Half-monitor roof reads as a plain gable with stone-textured end-profile triangles, and sliding end doors lack wood/X-bracing; gambrel barn unmodelled
footprintProblem: one-of-several
