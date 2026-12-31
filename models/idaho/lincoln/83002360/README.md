---
nrhp_ref: '83002360'
name: Berriochoa, Ignacio, Farm
state: idaho
county: lincoln
city: Dietrich
address: NW of Dietrich
gers_id: ac797e82-03b6-412e-9199-9ddaa449ed71
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.301556675
lat: 42.91938645
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002360
sculpt: sculpt.py
anchor:
  lon: -114.301556675
  lat: 42.91938645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006eb3c23e4b935cc03c951d2cad754540fd6daa494b935cc0534145d5af754540a81ec4294e935cc0768df1bcaf754540e4c3471f4e935cc060e1c913ad7545406eb3c23e4b935cc03c951d2cad754540
  bbox:
  - -114.3016457
  - 42.9193444
  - -114.3014676
  - 42.9194285
footprint_problem: one-of-several
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002360 — Berriochoa, Ignacio, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + house photo viewed: farm is lava-rock house approx 26x36 ft one-story hip-roofed, extended each end, approx 8 ft porch across front narrow dimension with shed roof below main eaves and stone porch walls enclosed above, full frame rear addition approx 9 ft wide making house almost 50 ft long, rubble walls sand mortar, double-hung windows with wood lintels; plus approx 30 ft square lava-rock barn with shallow gable roof and cupola (not modelled).

## Match decision

Chosen GERS ac797e82-03b6-412e-9199-9ddaa449ed71 v4, score 34.3, dist 5.7 m, area 128.5 m2, Overture 2026-12-16.0. Score 34.3, dist 5.7 m; 14.5x9.3 m / 128 m2 outline converges with house incl porch/addition/extensions; second candidate 5487b02b (169 m2, dist 29.3 m) not defensible as 30 ft square barn. One-of-several: barn not modelled.
Anchor = footprint ring vertex-mean (-114.301556675, 42.91938645), never the NRHP point
(-114.30169493899996, 42.919310074000066).
Footprint problem: one-of-several.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 3.4 m / total 5.6 m from nomination form,
documented dimensions and photo proportion.
Wall [0.27, 0.23, 0.2, 1], roof [0.38, 0.34, 0.3, 1], accent [0.08, 0.11, 0.14, 1], texture stone.
Gaps: Hip roof is documented, coloured dark shingle not beige; porch enclosure plain.

## Stage 5 fix (2026-12-31, after HELD stage-3 judge 3/2/2/3/3 = 2.60)

Front porch enclosure broken up: larger windows, framing posts, sill/head rails and porch side windows so it no longer renders as blank cream slabs; rear frame addition in light siding; continuous shed roofs. One-of-several: barn remains unmodelled - no defensible barn footprint, no invented mass added.
footprintProblem: one-of-several. Candidate equals `rounds/stage-5.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Stage 6 targeted fix (2026-12-31, after independent re-judge)

Massing rebuilt to documented plan along the long axis: porch (2.2 m, front narrow end) + lava-rock main house (9.8 x 7.9 m, hip roof eave 3.4/ridge 5.4 m) + rear addition (2.5 m). Porch enclosure and rear addition demoted: narrower, lower and dark weathered siding trim [0.46,0.40,0.33] instead of cream, so lava-rock main house dominates every elevation. Centred porch door + enclosure windows, main-house sash with wood lintels, addition windows; E/W inward-offset fix, proud openings, dark glazing. Render-verified 4 azimuths z-buffered. Barn unmodelled, keep. footprintProblem: one-of-several.
Candidate equals `rounds/stage-6.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Judge reviews

Judged: rounds/stage-3.gltf (independent judge, 4 rotations vs nomination text/photos)
Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Front porch enclosure renders as blank cream slabs; barn is unmodelled
footprintProblem: one-of-several
Final scores: 3/3/3/2/3 = 2.80
Verdict: HELD
Largest discrepancy: Cream rear addition/porch enclosure overwhelms the lava-rock house identity and the square barn is unmodelled
footprintProblem: one-of-several
Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Pale porch and rear-addition end blocks still dominate the narrow ends and the porch enclosure is under-windowed; square barn unmodelled
footprintProblem: one-of-several
