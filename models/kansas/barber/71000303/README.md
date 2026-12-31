---
nrhp_ref: '71000303'
name: Nation, Carry A., House
state: kansas
county: barber
city: Medicine Lodge
address: 211 W. Fowler Ave.
gers_id: 5033d8ba-c848-4139-8253-279d2ee1e716
overture_version: 1
status: held
held_reason: named footprint 82.9m from point, nearest rejected wrong
lon: -98.582035375
lat: 37.2755902875
eave_height_m: 3.6
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000303
sculpt: sculpt.py
anchor:
  lon: -98.582035375
  lat: 37.2755902875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000081bf4ea03ea558c0646d9dc948a342405cc6f25341a558c06aa09ee348a342402c42565c41a558c065bb8cac46a34240a97ddf6440a558c0008052a346a3424068bc636740a558c0362383dc45a3424045a165dd3fa558c0b9a57ad745a3424062ff2be13fa558c0fb2477d844a342402dd8fcae3ea558c06c6a8fcd44a3424081bf4ea03ea558c0646d9dc948a34240
  bbox:
  - -98.5821143
  - 37.2755372
  - -98.5819474
  - 37.2756619
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: named footprint 82.9m from point, nearest rejected wrong
  sculptor_agent: aafbf1bd-dfc5-4b64-93aa-00ec25b45383
  judge_agent: 8e371bab-1940-432c-9ce6-809441cb9e01
  fix_agent: e848a3b1-cd2c-4b5b-b193-53d2331f43e5
  rejudge_agent: 9c9cc10d-7b99-4eea-9c02-7da7dd4c0550
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000303 — Nation, Carry A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Ca.1882 one-story L-shaped red-brick dwelling, painted yellow, main block + ell, small rear wings added later. Main section three bays wide/one deep, ell one bay wide/two deep. Porch across front from middle bay of main block to ell: four white turned posts, single-pitch roof, turned balusters, three steps, grey wood floor. Two white front doors (parlor + central hall, transoms), white wood frames, low arched openings with radiating brick voussoirs, 1/1 sash, stone sills. Gable roof E-W ridge on main block, N-S ridge on ell, plain white cornices/gable overhangs, reshingled roof, one central red brick chimney on main section, metal flue on ell, chimney on rear additions, brick foundation/full basement. B/W Photos PDF viewed: front (south) elevation, main block left with porch centre, gable-front ell right, central chimney.

## Match decision

REASSIGNED by name/plan convergence, identity_held: chosen named 'Carrie Nation House' GERS score 15.4, dist 82.9 m, area 156.2 m2. Rejected nearest 928.9 m2 at 9.6 m (far too large for one-story house, likely museum/commercial complex) and 284.8/359.2 m2 neighbours at 23.6 m (oversize, unnamed). Named L-shaped 14.8x13.8 m footprint (north main bar + SE ell) matches nomination L-plan and photo; NRHP point appears offset NE toward Fowler Ave. Identity held for judge/coordinator.
Chosen GERS `5033d8ba-c848-4139-8253-279d2ee1e716` v1, score 15.4, dist 82.9 m, area 156.2 m².
Anchor = footprint ring vertex-mean (-98.582035375, 37.2755902875), never the NRHP point (-98.58104380599997, 37.275850157000036).

## Model / stages / palette / heights

1 Massing: north main bar (u -7..7.8, v 0.3..7.9) gable ridge E-W, SE ell (u 1..7.5, v -5.9..0.3) gable ridge N-S, both 3.6 m eave. 2 Openings: arched 1/1 windows + two front doors on south main facade/inner porch wall, ell gable-front arched window, side/rear arched windows. 3 Refinement: front porch in inner L corner (shed roof, four turned-post columns, rail, steps), white cornice bands, central brick chimney + ell flue. Palette yellow-painted brick / grey-brown shingles / white trim from nomination.

Heights eave 3.6 m / total 5.9 m. Eave 3.6m one-story + basement; total 5.9m main gable ridge from photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (round 2, `rounds/stage-5.gltf` = candidate): front porch widened across front from middle bay to ell and wrapping ell west face, four thicker turned posts plus ell posts, fuller balustrade, wider steps; two front doors enlarged; white cornice strengthened; central chimney warm roof material (red brick). Regression vs stage-3: L massing/cross gables/arched windows unchanged.

## Judge reviews

# Judge — 71000303 Nation, Carry A., House (independent judge, 2026-12-31)

Scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Front porch is too narrow/small in render versus NPS photo — nomination/photo show porch across front from middle bay of main block to ell with four turned posts, balusters and two front doors; model porch reads as a small canopy in the inner L corner and front-door rhythm is not legible.
footprintProblem: none

Evidence: nomination Section 7 + B/W photos in cache-ks1-2 (nation-ph-1..4, render-71000303.png). Ca.1882 one-story L-shaped yellow-painted brick, main block gable E-W, ell gable N-S, arched 1/1 windows with voussoirs, white trim/cornices, central brick chimney, ell flue.
Critique: L massing, crossing gables, chimney and arched ell window match photo well; code palette yellow brick/grey shingle/white trim correct (render washes colour). Openings/features lose a point for porch scale/legibility and weak white trim/balustrade. Named L footprint 82.9 m from NRHP point, nearest oversize candidates rightly rejected; plan convergence supports identity_held, footprint shape itself fits.
Regression/detail check: window regularity/arches preserved, chimney silhouette correct, no spurious dormers/signage/statue. Fix: widen porch to documented extent, strengthen posts/rail/steps and two-door front.

## Re-judge stage-5 (independent re-judge, 2026-12-31)

Final scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Two front doors remain partly obscured by the porch roof in render and the central chimney reads pale brown-grey rather than red brick, though both are present and correctly placed.
footprintProblem: none

Critique: Stage-5 fix addresses the stage-3 largest discrepancy — porch now runs across the front from the middle bay to the ell and wraps the ell west face, with thicker turned posts, fuller balustrade and wider steps legible in render, matching nomination/photo. L massing with crossing gables (main E-W, ell N-S), arched windows, white cornice, central chimney and ell flue all match evidence; yellow-painted brick/grey shingle/white trim palette correct in code (render washes colour). Named L footprint 82.9 m from NRHP point remains identity_held, but plan/shape convergence with the nomination L-plan supports it and footprint shape itself fits.
Regression/detail check vs stage-3: no regression; window arches/regularity preserved, porch complexity is evidence-based, chimney silhouette correct, no spurious dormers/signage/statue.
