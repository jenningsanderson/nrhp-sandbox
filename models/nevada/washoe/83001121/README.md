---
nrhp_ref: 83001121
name: Nortonia Boarding House
state: nevada
county: washoe
city: Reno
address: 150 Ridge St.
gers_id: 1d7b0fd9-632e-43f2-a06f-65abd7760cc5
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81396813333333
lat: 39.52200168888889
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001121
anchor:
  lon: -119.81396813333333
  lat: 39.52200168888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001c0000000ce5e90118f45dc0606cc60ecfc24340ac527aa617f45dc0507dd6ebccc243408ffaeb1516f45dc05b6d0f8ccdc243408f11f52716f45dc0317898f6cdc243401954c0e215f45dc0612a4712cec24340cbb6781d16f45dc0d13b1570cfc2434096d1c8e715f45dc05af10d85cfc24340e30f502b16f45dc06b28b517d1c243402aa50cc116f45dc0240626dcd0c2434012d66b1f17f45dc0d6ecdc0fd3c24340a0e9db3818f45dc0eea4749fd2c24340be30992a18f45dc0cace914bd2c24340537aa69718f45dc08fe4f21fd2c243402f2efaaf18f45dc08e9c3bb0d2c24340479edacf18f45dc0d690b8c7d2c2434047ccecf318f45dc03bccf2d0d2c243403bd9171a19f45dc05913b0c2d2c24340a647533d19f45dc02f66f09cd2c24340cfdd095119f45dc0883b2872d2c243409438865b19f45dc03b14aa40d2c243406ab9d85919f45dc01d71c806d2c2434070bec74f19f45dc0a7ca9cd3d1c24340e708cf3a19f45dc0416150a6d1c243405837de1d19f45dc0b9ab5791d1c24340e190b2ea18f45dc01844ff5fd0c24340a6a613bf18f45dc0b93bc670d0c2434059688c7b18f45dc0a8041fdecec243400ce5e90118f45dc0606cc60ecfc24340
  bbox:
  - -119.8140477
  - 39.5218787
  - -119.8138358
  - 39.5220661
publishable: false
footprint_problem: too-big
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
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001121 — Nortonia Boarding House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Two-and-half-story wood-frame Queen Anne/Colonial Revival boarding house, stone foundation, intersecting gables composition shingles, fish-scale gable ends, two-story rounded bays, L-shaped porch rounded corner turned columns/balustrade, porch roof balcony, dormers E/W/N (Section 7; photo north elevation).

Cache: `cache-tranche2-5b/83001121-Text.pdf`, `83001121-Photos.pdf`, `83001121-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 35.5, 4.5 m, 222 m2. Anchor = footprint ring vertex-mean (-119.8139681, 39.5220017),
never the NRHP point. Footprint 222 m2, score 35.5, dist 4.5 m,
Overture name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 3 front bays, 3 side/rear bays, 2 floor(s),
   rect openings, features ['rounded_bay', 'porch_round', 'dormers3', 'balcony'].
3. Materials/refinement: palette/texture (clapboard), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 6.4 m, total 10.2 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 6.7531633377075195 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 2.5/3/3/3/2 = 2.70 HELD. Largest discrepancy: 22.3x16m block in 222m2 fp; solid trim cylinder porch, single gable, fish-scale/rounded bays weak.
Fix: Shrunk 15x14m, intersecting gables + fish-scale panel, two rounded bays, L porch rounded corner columns/balustrade (solid cylinder removed), dormers E/W/N.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
