---
nrhp_ref: 83001123
name: Tyson House
state: nevada
county: washoe
city: Reno
address: 242 W. Liberty St.
gers_id: 1a50d7c1-9bd3-4082-9eba-bfd02ff37bcc
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81485922307692
lat: 39.52087256153846
eave_height_m: 6.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001123
anchor:
  lon: -119.81485922307692
  lat: 39.52087256153846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000b66a323e27f45dc05b446f4caac243404bb7dbe426f45dc098aa0f7fa8c243401706764625f45dc0928b7b3da9c2434082b9cc9f25f45dc05525db0aabc24340e1aafc7c25f45dc0f61ca21babc243408d36d8e525f45dc0f5ceb238adc243402e45a80826f45dc0e996c228adc24340878d0d3826f45dc0185dde1caec243401c333fed26f45dc0f486fbc8adc24340878a71fe26f45dc06b5b3920aec243402dc9a60128f45dc0dd161ba9adc24340b6acb13a28f45dc07e288705adc24340ec94fda927f45dc00e1df11aaac24340b66a323e27f45dc05b446f4caac24340
  bbox:
  - -119.8149554
  - 39.5207671
  - -119.8147751
  - 39.5209389
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001123 — Tyson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1904-06 two-and-half-story wood-frame Queen Anne/Colonial Revival, clapboard+shingles, octagonal 2.5-story corner tower peaked roof, three gables intersecting pyramidal/hipped roof, two 2.5-story slanted gabled bays + smaller square bay, rounded porch simple columns/balustrade (Section 7; photo northwest elevation).

Cache: `cache-tranche2-5b/83001123-Text.pdf`, `83001123-Photos.pdf`, `83001123-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 39.6, 0.4 m, 191 m2. Anchor = footprint ring vertex-mean (-119.8148592, 39.5208726),
never the NRHP point. Footprint 191 m2, score 39.6, dist 0.4 m,
Overture name "L'essence Day Spa & Salon", sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 3 front bays, 3 side/rear bays, 2 floor(s),
   rect openings, features ['turret', 'porch_round', 'gables_front2'].
3. Materials/refinement: palette/texture (clapboard), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 6.6 m, total 11.0 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 6.251683712005615 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3/3/3/3/3.5 = 3.10 HELD. Largest discrepancy: Cross gables oversize to ridge, solid rounded-porch cylinder, slanted bays/shingle gables absent.
Fix: Slanted gabled bays + square bay, shingle gable panels, third gable lowered, porch columns/balustrade only, tower windows each level.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
