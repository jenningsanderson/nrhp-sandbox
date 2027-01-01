---
nrhp_ref: '91000310'
name: Hubbard, William and Mabel Donahoo, House
state: oklahoma
county: tillman
city: Grandfield
address: 323 E. 5th St.
gers_id: 7fa90e24-d017-4b4b-b5fd-04da4fa0e5e2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix, awaiting re-judge; point-in named footprint score
  90 but area 921m2 is lot-scale, identity_held footprint too-big
lon: -98.67984935
lat: 34.22733952
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000310
sculpt: sculpt.py
anchor:
  lon: -98.67984935
  lat: 34.22733952
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ac4324f980ab58c0a25ae95a201d4140a4bcfb8884ab58c078ad2935201d4140cef68d5484ab58c0bbfbd291121d4140d67db6c480ab58c050e9bbb6121d4140ac4324f980ab58c0a25ae95a201d4140
  bbox:
  - -98.6799643
  - 34.2271292
  - -98.6797344
  - 34.2275499
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; stage-5 fix, awaiting re-judge; point-in named footprint
    score 90 but area 921m2 is lot-scale, identity_held footprint too-big
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000310 — Hubbard, William and Mabel Donahoo, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 3.5/3/3/3/2 = 2.90 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence

1919 two-story frame Craftsman/Prairie house, dark-red clapboard white trim, low cross-gabled wood-shingle roof wide eaves exposed rafters, shed dormer, wrap-around porch brick/wood square columns brick railings, 4-over-1 triplet windows banding second story, offset entry. Photos viewed. Footprint is named Hubbard Mansion 20x46m lot-scale polygon, far larger than house; house modelled as ~17x16m mass in north portion of footprint centred on the NRHP point (stage-5; was south portion), footprint_problem too-big/lot.

## Match decision

Chosen GERS `7fa90e24-d017-4b4b-b5fd-04da4fa0e5e2` v1, score 90.0, dist 0.0 m,
area 921.3 m², sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m']. point-in named footprint score 90 but area 921m2 is lot-scale, identity_held footprint too-big; margin 70.2 over next candidate score 19.8.
Anchor = footprint ring vertex-mean (-98.67984935, 34.22733952), never the NRHP point [-98.67983092199995, 34.22747771100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.0×16.0 m block on footprint axes (u at 181.4°, front at -v (south, stage-5), centre offset 0.0,-13.0 (stage-5: north portion, centred on NRHP point)), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.

4. Judge gate (stage 4): 3.5/3/3/3/2 = 2.90 HELD — largest discrepancy: footprint is 921 m2 lot-scale polygon (20x46 m); house modelled ~17x16 m in south portion, so placement/scale within footprint is unverified.
5. Fix round (stage 5): house re-placed in north portion of lot polygon centred on NRHP point (was ~28 m away at south end), front facing south; triplet 4/1 banding, brick porch railings/square columns on wrap porch, rafter brackets, offset entry; lot-scale flag unchanged. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 6.4 m / total 9.0 m from story count, nomination dimensions and
photo proportion. Palette wall [0.38, 0.16, 0.13, 1], roof [0.3, 0.26, 0.22, 1], accent [0.88, 0.85, 0.78, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 91000310 Hubbard, William and Mabel Donahoo, House
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3/2 = 2.90
Verdict: HELD
Largest discrepancy: footprint is 921 m2 lot-scale polygon (20x46 m); house modelled ~17x16 m in south portion, so placement/scale within footprint is unverified.
footprintProblem: too-big
Critique: Two-story Craftsman/Prairie massing, low cross-gable roof, shed dormer, wrap porch on columns and dark-red/white palette coded; triplet 4/1 banding and brick porch railings thin in render.
Regression/detail check: Windows/porch columns regular; dormer/chimney documented, no spurious spire.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3/2 = 3.10
Verdict: HELD
Largest discrepancy: lot-scale too-big footprint unchanged; house re-placed on NRHP point, placement within lot still unverified.
footprintProblem: too-big
