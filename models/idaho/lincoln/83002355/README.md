---
nrhp_ref: '83002355'
name: American Legion Hall
state: idaho
county: lincoln
city: Shoshone
address: 107 W. A St.
gers_id: 787dcafd-b2c2-411c-af57-02b2687700e0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.407921125
lat: 42.9344095
eave_height_m: 4.3
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002355.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002355.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002355
sculpt: sculpt.py
anchor:
  lon: -114.407921125
  lat: 42.9344095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c976be9f1a9a5cc05b971aa19f774540e08442041c9a5cc052b9895a9a774540c7f484251e9a5cc06f9eea909b7745409d2d20b41e9a5cc029266f8099774540e65b1fd61b9a5cc077f700dd977745400a4ca7751b9a5cc0463f1a4e997745408e9257e7189a5cc077f700dd977745406519e258179a5cc0f705f4c29d774540c976be9f1a9a5cc05b971aa19f774540
  bbox:
  - -114.408124
  - 42.934322
  - -114.407675
  - 42.934559
footprint_problem: too-big
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002355 — American Legion Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo from north viewed: tall one-story lava-rock American Legion Hall approx 44x36 ft, basement, gable roof wide exposed eaves, dark green diamond shingles, decorative gable shingles, gabled overdoor over centered porch entrance with small round symbol (plain disc, no star), approx 8 ft inset porch wrapping right corner as outset porch across two-thirds of right wall, battered stone porch columns/piers with tapered square wood columns, sandstone quoins/coping, front door with sidelights, window left of door with sandstone lintel/sill.

## Match decision

Chosen GERS 787dcafd-b2c2-411c-af57-02b2687700e0 v2, score 90.0, dist 0.0 m, area 479.2 m2, Overture 2026-12-16.0. Point-in-footprint score 90 but 479 m2 merged outline is too-big vs documented 147 m2 hall; hall modelled at documented size in north portion of outline.
Anchor = footprint ring vertex-mean (-114.407921125, 42.9344095), never the NRHP point
(-114.40789871199996, 42.93437232500003).
Footprint problem: too-big.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 4.3 m / total 6.9 m from nomination form,
documented dimensions and photo proportion.
Wall [0.25, 0.21, 0.18, 1], roof [0.22, 0.3, 0.24, 1], accent [0.08, 0.11, 0.14, 1], texture stone.
Gaps: Merged neighbour portion not modelled; symbol as plain disc only.

## Stage 5 fix (2026-12-31, after HELD stage-3 judge 4/3/3/4/2 = 3.20)

Wraparound porch strengthened: pale tapered columns with capitals on stone piers front and east side, porch beam, exposed rafter tails, pedimented gabled overdoor with plain disc (no star), light decorative gable shingles. Too-big merged footprint (over 3x documented hall) unchanged; hall stays at documented size in north portion.
footprintProblem: too-big. Candidate equals `rounds/stage-5.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Judge reviews

Judged: rounds/stage-3.gltf (independent judge, 4 rotations vs nomination text/photos)
Scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Merged footprint is over three times the documented hall area; wraparound porch and gabled overdoor are weak
footprintProblem: too-big
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Intersecting/mangled roof planes and blank beige gables (not red/green shingle courses); merged footprint over 3x documented hall
footprintProblem: too-big
