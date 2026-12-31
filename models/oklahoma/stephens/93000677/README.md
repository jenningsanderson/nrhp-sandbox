---
nrhp_ref: '93000677'
name: Chrislip, H. C., House
state: oklahoma
county: stephens
city: Duncan
address: 709 N. 14th St.
gers_id: 60ea70d4-8e57-4547-af70-49e01d3b4aec
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.96505989
lat: 34.5111376
eave_height_m: 3.5
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000677.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000677.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000677
sculpt: sculpt.py
anchor:
  lon: -97.96505989
  lat: 34.5111376
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008a7269fcc27d58c0b76686e86b414140973d6425c17d58c052fd39bb6b414140086c7308c17d58c0af2715e86e4141402aa67796c57d58c0976f7d586f4141409514b3b9c57d58c0bde13e726b4141402431f77fc47d58c0cff00b546b41414066db696bc47d58c0e612fd906d414140731992eec27d58c05125146c6d4141408a7269fcc27d58c0b76686e86b414140
  bbox:
  - -97.9651932
  - 34.5110879
  - -97.9649068
  - 34.5112105
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000677 — Chrislip, H. C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 2.5/2/2.5/3/2.5 = 2.50 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

1928 one-story Mission Revival concrete/stucco adobe-sand house, 30-ft east facade, 19x8.5-ft arcaded porch with four bold 6x4-ft arched openings + 7.5-ft center arch entry, curvilinear front gable pierced by arched bell niche with bell, flat roof irregular parapet cone finials at corners, clay viga drainage pipes, 4/1 windows, flower boxes in arches. Photo viewed: arched arcade, bell gable, textured stucco.

## Match decision

Chosen GERS `60ea70d4-8e57-4547-af70-49e01d3b4aec` v4, score 90.0, dist 0.0 m,
area 248.2 m², sources Microsoft ML Buildings. Score 90.0 point-in-footprint area 248 m2 bbox 25.6x13.2 m includes rear garage/carport merged west; house modelled at east portion, footprint merged flagged.
Anchor = footprint ring vertex-mean (-97.96505989, 34.51113760), never the NRHP point
(-97.96496217599997, 34.511193251000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -3.3°,
   u -11.9..13.6 m, v -5.8..7.4 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

4. Judge gate (stage 4): 2.5/2/2.5/3/2.5 = 2.50 HELD — largest discrepancy: floating windows detached from the block in render (frame mismatch) and curvilinear bell gable/arcaded porch read only at one corner; footprint merged with rear garage/carport.
5. Fix round (stage 5): all openings on wall planes (arcade inside porch front, side/west openings on house, not merged garage); stepped curvilinear bell gable with niche+bell, flower boxes, viga pipes, cone finials. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 3.5 m / total 5.6 m from nomination
description and photo proportion. Palette wall [0.82, 0.72, 0.58, 1] roof [0.66, 0.42, 0.3, 1]
accent [0.35, 0.28, 0.22, 1], texture stucco. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 93000677 Chrislip, H. C., House
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/2/2.5/3/2.5 = 2.50
Verdict: HELD
Largest discrepancy: floating windows detached from the block in render (frame mismatch) and curvilinear bell gable/arcaded porch read only at one corner; footprint merged with rear garage/carport.
footprintProblem: merged
Critique: One-story Mission Revival stucco massing, flat parapet, cone finials and arched openings coded; bell niche, viga pipes and flower boxes thin, house modelled at east portion of merged footprint.
Regression/detail check: Arches regular at porch, but floating openings are a clear regression; finials documented.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: merged garage/carport footprint unchanged; floating openings fixed, bell gable/arcade now on wall planes.
footprintProblem: merged
