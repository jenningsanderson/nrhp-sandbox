---
nrhp_ref: '92000307'
name: Foster, Blacky, House
state: idaho
county: idaho
city: Shoup
address: Along Salmon R. W of Shoup, Bitterroot NF
gers_id: cc9ef13d-2736-4d94-91b8-a989dbb9c33c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.97583781666667
lat: 45.48594935
eave_height_m: 2.55
total_height_m: 3.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000307
sculpt: sculpt.py
anchor:
  lon: -114.97583781666667
  lat: 45.48594935
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ef1ea0fb72be5cc0986835c934be464017f19d9875be5cc08be88d4935be46408e97c9cb75be5cc06fefbf3a33be4640a7107e9873be5cc0042560cf32be46400630c09973be5cc0f8ec6fbf32be46408f44793073be5cc004f74dab32be4640ef1ea0fb72be5cc0986835c934be4640
  bbox:
  - -114.9759397
  - 45.4859213
  - -114.975768
  - 45.4860012
footprint_problem: unsure-match
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000307 — Foster, Blacky, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged), `stage-5.gltf` (judge fix,
= candidate). No stage-4 (judge gate). Status held: below pass bar,
awaiting independent re-judge.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photos (south and north sides) viewed: single-room log house, gable roof, three tiers of large round horizontal logs with corner-notching, vertical pole walls above, vertical half-log gables, peeled logs, stone foundation, asphalt roof; south gable front with door right and multi-pane window left, north side plain vertical poles.

## Match decision

Chosen GERS cc9ef13d-2736-4d94-91b8-a989dbb9c33c v4, score 22.8, dist 17.2 m, area 88.4 m2, Overture 2026-12-16.0. Nearest footprint 17.2 m (assumptive <=25 m), score 22.8; 88 m2 outline too large for single-room cabin, cabin modelled at photo scale inside extents; flagged unsure-match. No other candidate within 32 m.
Anchor = footprint ring vertex-mean (-114.97583781666667, 45.48594935), never the NRHP point
(-114.97555783499996, 45.48592414600006).
Footprint problem: unsure-match.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 90°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 2.55 m / total 3.95 m from nomination form,
documented dimensions and photo proportion.
Wall [0.28, 0.2, 0.13, 1], roof [0.34, 0.3, 0.26, 1], accent [0.08, 0.1, 0.12, 1], texture clapboard.
Gaps: Remote wilderness site, identity assumptive; exact plan dimensions not in nomination.

## Judge reviews

Independent judge (did not sculpt): scores massing/openings/features/
materials/footprint 3/3/3/3/2 = 2.80, verdict HELD (pass bar mean >= 3.5, none < 3,
footprint >= 3). Largest discrepancy: Unsure/oversized footprint; vertical-pole upper walls and half-log gables not distinct, front window shopfront-like, foundation in light trim, roof overhang heavy.
footprintProblem: unsure-match

## Stage 5 fix (2026-12-31)

Vertical pole strips on upper walls and gable ends, plain sash front window with single mullion, stone-dark foundation and log-tier bands, reduced roof overhang, asphalt-dark roof. Match remains assumptive/oversized - held.
Regression check: documented opening counts/bay rhythm retained, plain
sash/arch openings (no X/star), no lettering/statue, all added geometry
grounded/seated, wall baseColorFactor documented colour (not beige).
Awaiting independent re-judge; no new scores claimed.

## Stage 6 fix (2026-12-31, after HELD stage-5 judge 3/3/3/3/2 = 2.80)

Single-room cabin shrunk to 6.0 x 4.8 m at photo scale (eave 2.55 / total 3.95 m) inside the oversized unsure footprint; three log tiers, vertical pole upper walls and half-log gables refitted to the smaller plan. Unsure-match unchanged.
footprintProblem: unsure-match. Candidate equals `rounds/stage-6.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.
