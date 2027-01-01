---
nrhp_ref: '88001380'
name: Speer School
state: oklahoma
county: choctaw
city: Hugo
address: Off US 271 E on a county road
gers_id: c0480227-0ba5-460e-aaab-e6f4c335b8cc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix, awaiting re-judge; identity_held assumptive nearest
lon: -95.54833965
lat: 34.1136464
eave_height_m: 3.3
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001380
sculpt: sculpt.py
anchor:
  lon: -95.54833965
  lat: 34.1136464
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009307d8fd19e357c0546694788a0e4140cb8866f915e357c0ef586c938a0e41403ce5870016e357c08ee89e758d0e41400564f9041ae357c0f3f5c65a8d0e41409307d8fd19e357c0546694788a0e4140
  bbox:
  - -95.5484631
  - 34.1136008
  - -95.5482162
  - 34.113692
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; stage-5 fix, awaiting re-judge; identity_held assumptive
    nearest
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001380 — Speer School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 3.5/3/3/3/2.5 = 3.00 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

ca.1936 WPA Speer School, two-room single story rectangular 60x30 ft, undressed uncoursed native sandstone, hipped roof with gable over frontal centrally placed recessed two-door entryway, rear classroom windows reach eaves, front wooden sash by twos, concrete sills. Photo caption front NW view (photo sheet viewed).

## Match decision

Chosen GERS `c0480227-0ba5-460e-aaab-e6f4c335b8cc` v4, score 33.0, dist 7.0 m,
area 219.9 m², sources Microsoft ML Buildings. Score 33.0 dist 7.0 m area 220 m2 vs documented 167 m2, bbox 22.6x9.7 m vs 18.3x9.1 m; nearest <=25 m assumptive, identity_held.
Anchor = footprint ring vertex-mean (-95.54833965, 34.11364640), never the NRHP point
(-95.54853618499999, 34.11370548000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.9°,
   u -11.3..11.3 m, v -4.9..4.9 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

4. Judge gate (stage 4): 3.5/3/3/3/2.5 = 3.00 HELD — largest discrepancy: identity_held assumptive nearest; footprint 22.6x9.7 m/220 m2 vs documented 60x30 ft/167 m2 too long.
5. Fix round (stage 5): modelled at documented 60x30 ft centred in too-long footprint; front sash-by-twos, rear windows to eaves, recessed two-door entry gable on stone columns, concrete sills; identity_held unchanged. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 3.3 m / total 5.4 m from nomination
description and photo proportion. Palette wall [0.55, 0.44, 0.35, 1] roof [0.42, 0.38, 0.34, 1]
accent [0.9, 0.87, 0.8, 1], texture stone. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 88001380 Speer School
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest; footprint 22.6x9.7 m/220 m2 vs documented 60x30 ft/167 m2 too long.
footprintProblem: too-big
Critique: Single-story stone school, hipped roof with gable over recessed central two-door entry and porch columns present; front sash-by-twos/rear eaves windows sparse in render.
Regression/detail check: Openings regular; entry gable present, no spurious chimney/dormers.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest and too-long footprint unchanged; documented 60x30 ft school now centred with sash-by-twos.
footprintProblem: too-big
