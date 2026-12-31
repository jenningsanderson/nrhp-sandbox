---
nrhp_ref: 00001039
name: Brittain--Garvin House
state: oklahoma
county: stephens
city: Duncan
address: 411 North 9th St.
gers_id: 2ac03aeb-1267-426e-823c-5a7aeedfe1c9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.95793401
lat: 34.50717011
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001039.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001039.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001039
sculpt: sculpt.py
anchor:
  lon: -97.95793401
  lat: 34.50717011
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000664007a74f7d58c0d5207134ec4041409060f426507d58c0f89a2f40ec4041402437d439507d58c0e87d2df9e9404140e44d7e8b4e7d58c0291197d2e940414013e923954e7d58c0e8df89b4e8404140f0468bd84c7d58c095b31c8de84041405c59a2b34c7d58c0fe8579eaec40414060240f9f4f7d58c08164952ded404140664007a74f7d58c0d5207134ec404140
  bbox:
  - -97.9580216
  - 34.5070969
  - -97.9578065
  - 34.5072381
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001039 — Brittain--Garvin House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 3.5/3/3/3/3.5 = 3.20 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

c.1916 two-story Prairie School, L plan base to street, brick foundation, full-width east front porch elevated 4 ft on brick with four large battered piers + hipped porch roof, porte-cochere south on battered piers, offset south entry oversize door with beveled sidelights, tripartite windows, 7 second-floor 9/1 windows front, striped wooden awnings c.1937, wide eaves brackets, north shouldered exterior brick chimney, hipped main roof. Photo viewed: awnings, porch piers, porte-cochere.

## Match decision

Chosen GERS `2ac03aeb-1267-426e-823c-5a7aeedfe1c9` v4, score 37.3, dist 2.7 m,
area 237.9 m², sources Microsoft ML Buildings. Score 37.3 dist 2.7 m area 238 m2, margin 23.8; identity confident.
Anchor = footprint ring vertex-mean (-97.95793401, 34.50717011), never the NRHP point
(-97.95782138999999, 34.507254991000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -3.1°,
   u -7.8..11.3 m, v -7.5..7.3 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

4. Judge gate (stage 4): 3.5/3/3/3/3.5 = 3.20 HELD — largest discrepancy: full-width porch on four battered piers, porte-cochere and striped awnings are thin/flattened; L-plan and tripartite/9/1 window rhythm sparse in render.
5. Fix round (stage 5): front openings on main east wall (7 upper 9/1, tripartite ground groups, sidelit entry), battered two-tier porch piers, porte-cochere opened to piers only, sloped striped awnings, eave brackets. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 6.4 m / total 8.6 m from nomination
description and photo proportion. Palette wall [0.78, 0.72, 0.62, 1] roof [0.32, 0.3, 0.29, 1]
accent [0.3, 0.26, 0.22, 1], texture weatherboard. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 00001039 Brittain--Garvin House
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: full-width porch on four battered piers, porte-cochere and striped awnings are thin/flattened; L-plan and tripartite/9/1 window rhythm sparse in render.
footprintProblem: none
Critique: Two-story Prairie massing, hipped roof, wide eaves, north shouldered chimney and confident footprint (37.3, 2.7 m) fit; weatherboard palette coded.
Regression/detail check: Windows/awnings regular; chimney documented, no spurious dormers.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3/3.5 = 3.40
Verdict: HELD
Largest discrepancy: porch/porte-cochere/awnings now read; L-plan/weatherboard detail still simplified, mean below pass bar.
footprintProblem: none
