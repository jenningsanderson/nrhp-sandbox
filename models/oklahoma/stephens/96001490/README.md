---
nrhp_ref: '96001490'
name: Duncan Armory
state: oklahoma
county: stephens
city: Duncan
address: 100 ft. from jct. of 14th St. and unmarked alley between Fuqua Park and Ash
  Ave.
gers_id: e5bf57f5-ca1f-48a6-8a8b-edd0e48a91e3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix, awaiting re-judge; identity_held name/size convergence
lon: -97.9658079
lat: 34.5056634
eave_height_m: 5.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001490.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001490.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001490
sculpt: sculpt.py
anchor:
  lon: -97.9658079
  lat: 34.5056634
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ebba01b0cb7d58c04b051555bf404140b2440ce0d27d58c0a90716d1c04041409989d816d47d58c0577c43e1b3404140b52eda88cc7d58c03408bd48b2404140ebba01b0cb7d58c04b051555bf404140
  bbox:
  - -97.9660699
  - 34.5054408
  - -97.9655571
  - 34.5058843
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; stage-5 fix, awaiting re-judge; identity_held name/size convergence
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001490 — Duncan Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 3.5/2.5/3/3/2.5 = 2.90 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

1935-37 WPA Duncan Armory, one-story 120x140 ft native sandstone, south barrel-roof drill hall roll roofing, flat tar/gravel north admin/garage, parapeted north entrance bay with piers, corner pilasters arched towers at drill-hall corners, narrow vertical steel hopper windows, overhead vehicle doors, 1992 concrete steps/ramp. Photo viewed: stone entry bay with MUSEUM sign, steps, barrel behind.

## Match decision

Chosen GERS `e5bf57f5-ca1f-48a6-8a8b-edd0e48a91e3` v2, score 4.7, dist 35.3 m,
area 1838.9 m², sources OpenStreetMap, Microsoft ML Buildings. REJECTED small 77 m2 neighbour; chose 1839 m2 footprint named 'Stephens County Historical Museum' (armory's museum reuse, photo MUSEUM sign), bbox 45x43 m vs documented 42.7x36.6 m. Score 4.7 dist 35.3 m; identity by name+size convergence, identity_held.
Anchor = footprint ring vertex-mean (-97.96580790, 34.50566340), never the NRHP point
(-97.96546020499994, 34.506147605000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 83.9°,
   u -22.5..22.4 m, v -20.8..21.8 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

4. Judge gate (stage 4): 3.5/2.5/3/3/2.5 = 2.90 HELD — largest discrepancy: identity_held name/size convergence (4.7, 35.3 m); bbox 45x43 m vs 120x140 ft, barrel drill hall flattened and arched corner towers/entry bay underscaled.
5. Fix round (stage 5): modelled at documented 120x140 ft; faceted barrel drill hall with arched end walls, cylindrical arched corner towers, enlarged parapeted entry bay/sign panel/piers, overhead doors, long-side pilasters; identity_held unchanged. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 5.6 m / total 9.0 m from nomination
description and photo proportion. Palette wall [0.58, 0.48, 0.38, 1] roof [0.4, 0.38, 0.36, 1]
accent [0.28, 0.27, 0.26, 1], texture stone. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 96001490 Duncan Armory
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: identity_held name/size convergence (4.7, 35.3 m); bbox 45x43 m vs 120x140 ft, barrel drill hall flattened and arched corner towers/entry bay underscaled.
footprintProblem: too-big
Critique: Native sandstone armory massing, flat admin/garage section, pilasters and narrow steel windows coded; museum-reuse name convergence flagged, overhead doors sparse.
Regression/detail check: Openings regular where present; barrel silhouette understated, no spurious dormers.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 4/3/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity_held name/size convergence unchanged; documented dims, barrel hall and corner towers now read.
footprintProblem: too-big
