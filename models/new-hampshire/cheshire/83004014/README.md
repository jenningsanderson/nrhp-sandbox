---
nrhp_ref: 83004014
name: Burpee Farm
state: new-hampshire
county: cheshire
city: Dublin
address: Burpee Rd.
gers_id: 2ee3d790-79f3-4a4a-a058-f2c6ea846daf
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-4): Chosen GERS `2ee3d790-79f3-4a4a-a058-f2c6ea846daf`
  v4, score 23.2, dist 16.8 m, area 195.9 m². assumptive identity_held: nearest footprint
  16.8m, score 23.2, L-shaped ML outline (south main block + north ell) converges
  with Cape house + rear ell; next... footprint fit 2 (JUDGE, mean 3.00 HELD)'
lon: -72.07044066666667
lat: 42.872350833333336
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004014
sculpt: sculpt.py
anchor:
  lon: -72.07044066666667
  lat: 42.872350833333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b7442e38830452c0f5ba4560ac6f454010768a55830452c02e008dd2a56f4540f981ab3c810452c08d08c6c1a56f4540598ae42b810452c0b5334c6da96f454088f4dbd7810452c0b5334c6da96f4540cfba46cb810452c0253fe257ac6f4540b7442e38830452c0f5ba4560ac6f4540
  bbox:
  - -72.070516
  - 42.872246
  - -72.070384
  - 42.872448
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-4): Chosen GERS `2ee3d790-79f3-4a4a-a058-f2c6ea846daf`
    v4, score 23.2, dist 16.8 m, area 195.9 m². assumptive identity_held: nearest
    footprint 16.8m, score 23.2, L-shaped ML outline (south main block + north ell)
    converges with Cape house + rear ell; next... footprint fit 2 (JUDGE, mean 3.00
    HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004014 — Burpee Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

1793 1.5-story central-chimney Cape farmhouse, asymmetric facade (door off center), narrow openings, red painted clapboard, 2/2 sash (orig 9/6), one-story rear ell (c.1900, dormers added), barn foundations nearby (barn torn down c.1960, not modelled). Photo viewed: long eave facade, steep gable roof, central brick chimney, sparse windows, door right of center.

## Match decision

Chosen GERS `2ee3d790-79f3-4a4a-a058-f2c6ea846daf` v4, score 23.2, dist 16.8 m,
area 195.9 m². assumptive identity_held: nearest footprint 16.8m, score 23.2, L-shaped ML outline (south main block + north ell) converges with Cape house + rear ell; next candidate 131m rejected by distance.
Anchor = footprint ring vertex-mean (-72.07044066666667, 42.872350833333336), never the NRHP point
(-72.07049550999994, 42.87209604700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0°),
   roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: chimneys, porch/pergola/verandah, bands, steps as documented.

Eave 3.4m/total 6.4m from 1.5-story Cape form + photo proportion; no Overture height. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 2.80, FP2 too-big): modelled at Cape scale inside oversize L footprint - main 10.7x8.0m, ell 4.6x7.0m 1-storey; dormers moved from main south slope to rear ell slopes; brick chimney, stone (roof-mat) foundation replacing white accent. Saved `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 83004014 Burpee Farm
Judge agent: separate judge 7fc15b46-73a7-4bbb-91cb-98a226a1574b
Scores: M/O/F/Mat/FP = 2/3/3/4/2 = 2.80
Final scores: 2/3/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Shrink main/ell depths to Cape scale and move dormers to the rear ell; current 10.7x12.4m main plus 7.1x9.9m ell inflates the farmhouse.
footprintProblem: too-big
Inventory/photo: 1.5-storey central-chimney Cape, asymmetric door, narrow openings, red clapboard, 2/2 sash, one-storey rear ell with later dormers. Model has asymmetric facade, central chimney and red clapboard. But main and ell are both near-square deep blocks, so massing reads as two large gabled houses, and dormers are placed on the main south slope rather than the ell. White accent chimney/foundation is wrong. Assumptive L footprint is too big/complex for the documented Cape-plus-ell.
Regression/detail pass: window regularity and silhouette details (chimneys, dormers, tower/pergola/gambrel/Mansard as applicable) checked against NPS text/photos; identity scrutiny applied to assumptive matches flagged in README.

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Footprint remains oversize/assumptive for Cape+ell; verify identity/scale against L outline.
footprintProblem: too-big
Main shrunk to 10.7x8.0m Cape and ell to subordinate 4.6x7.0m inside footprint, dormers correctly moved to rear ell, brick central chimney and stone foundation replace white accent. Asymmetric door/sparse sash and red clapboard retained, no regression. Improvement from prior 2.80, still held on footprint fit 2.
