---
nrhp_ref: '78001067'
name: State Bank of Kooskia
state: idaho
county: idaho
city: Kooskia
address: 1 S. Main St.
gers_id: 7542e04a-1ea4-4fbe-9e57-abe675a3c443
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.9785804
lat: 46.140009825
eave_height_m: 5.2
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001067.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001067.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001067
sculpt: sculpt.py
anchor:
  lon: -115.9785804
  lat: 46.140009825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000af0b3f389ffe5cc04b1d893cee114740dc69c6fda2fe5cc0dfae4d19ee1147402a3520e7a2fe5cc0e2c0f572e9114740fcd698219ffe5cc0b86f5a95e9114740af0b3f389ffe5cc04b1d893cee114740
  bbox:
  - -115.9786982
  - 46.1399368
  - -115.9784626
  - 46.1400829
footprint_problem: too-big
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001067 — State Bank of Kooskia

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo from northwest viewed: 1912 one-story 25x50 ft brick bank, inset corner entry with stone column supporting round-arched corner porch, brick pilasters, round arches with brick keystones, corbelled brick band capped by stone band, brick parapet with stone capstones, windows with stone sills/lintels and three square transoms, later one-story brick rear addition making L plan (not in nomination).

## Match decision

Chosen GERS 7542e04a-1ea4-4fbe-9e57-abe675a3c443 v2, score 90.0, dist 0.0 m, area 278.8 m2, Overture 2026-12-16.0. Point-in-footprint score 90 but 279 m2 / 18.2x16.1 m outline is too-big vs documented 116 m2 bank - merged with addition/neighbour; bank modelled at NW portion at documented size, lower addition to east.
Anchor = footprint ring vertex-mean (-115.9785804, 46.140009825), never the NRHP point
(-115.97862576999995, 46.14000575600005).
Footprint problem: too-big.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 5.2 m / total 6.1 m from nomination form,
documented dimensions and photo proportion.
Wall [0.45, 0.24, 0.18, 1], roof [0.35, 0.32, 0.3, 1], accent [0.08, 0.11, 0.14, 1], texture brick.
Gaps: Exact split between bank and merged neighbour inferred; BANK lettering/sign not modelled.

## Stage 5 fix (2026-12-31, after HELD stage-3 judge 3/3/2/3/2 = 2.60)

Inset corner entry made readable: recessed diagonal entry wall with door and transom field, round arches flanking the corner on both street facades, larger pale stone corner column with plinth and capital, arch keystones, stone parapet cap band and parapet piers. Too-big merged footprint unchanged; bank stays at documented size, addition lower.
footprintProblem: too-big. Candidate equals `rounds/stage-5.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Judge reviews

Judged: rounds/stage-3.gltf (independent judge, 4 rotations vs nomination text/photos)
Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Inset corner entry with stone column, round arches and parapet ornament are not readable
footprintProblem: too-big
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged too-big addition dominates and brick-textured roof/grey triangle plus weak corner column obscure the inset arched entry
footprintProblem: too-big
