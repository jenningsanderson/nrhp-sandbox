---
nrhp_ref: 83004025
name: Foothill Farm
state: new-hampshire
county: cheshire
city: Dublin
address: Old Troy Rd.
gers_id: a5c5911b-22c6-4f04-8efc-c18794abb9bf
overture_version: 4
status: finished
held_reason: null
lon: -72.1042462875
lat: 42.896561500000004
eave_height_m: 6.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004025.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004025.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004025
sculpt: sculpt.py
anchor:
  lon: -72.1042462875
  lat: 42.896561500000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009051f932ac0652c0e8e4fb98c5724540e4f32feeab0652c0ae5cb928c4724540be56f8e9ae0652c0e475b3f5c2724540add799e7ad0652c08166c691bd724540d87624a8ab0652c0f8f24c79be7245401907f247ac0652c03e096ccec1724540afbb2f1da90652c0d266e613c3724540f767f5c4a90652c029e8f692c67245409051f932ac0652c0e8e4fb98c5724540
  bbox:
  - -72.1044259
  - 42.8964102
  - -72.1040719
  - 42.896685
publishable: true
footprint_problem: unsure-match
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
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004025 — Foothill Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

c.1914 white frame 2.5-story gambrel-roofed Dutch Colonial Revival house, enclosed verandah, balconied dormer above central bay window, 2/2 windows; attached at right angles gambrel barn of similar size/style via short 1.5-story gabled ell with double shed dormer; all white clapboard, broad gambrel ends, two house chimneys. Photo viewed: house left with verandah/bay/balcony dormer, ell centre, gambrel barn right. Gambrel approximated with steep gable + shed dormers (no gambrel primitive).

## Match decision

Chosen GERS `a5c5911b-22c6-4f04-8efc-c18794abb9bf` v4, score 28.8, dist 11.2 m,
area 394.3 m². assumptive identity_held: nearest 11.2m, score 28.8, 394.3m2 L-shaped complex outline converges with house+ell+barn at right angles; next candidate 80.5m rejected by distance.
Anchor = footprint ring vertex-mean (-72.1042462875, 42.896561500000004), never the NRHP point
(-72.10393323199997, 42.89658360000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 15°),
   roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: chimneys, porch/pergola/verandah, bands, steps as documented.

House eave 6.5m/total 9.5m, barn eave 5.0/total 8.5m from 2.5-story forms+photo; Overture height 4.25m rejected as ML underestimate. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.00): true gambrel profiles built for house and barn (steep lower slope, break at 7.5/6.7m, shallow upper gable, gambrel-profile end walls) replacing steep gables; enclosed verandah glazing, projecting bay, balconied dormer on lower slope, brick chimneys. Saved `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 83004025 Foothill Farm
Judge agent: separate judge 7fc15b46-73a7-4bbb-91cb-98a226a1574b
Scores: M/O/F/Mat/FP = 2/3/3/4/3 = 3.00
Final scores: 2/3/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Build true gambrel profiles for house and barn; steep gables erase the defining Dutch Colonial silhouette.
footprintProblem: complex
Inventory/photo: white 2.5-storey gambrel Dutch Colonial house, enclosed verandah, balconied dormer over central bay, 2/2 sash, right-angle gambrel barn via 1.5-storey ell with double shed dormer, two chimneys. Model has L complex, verandah roof/columns, bay, balcony dormer, ell dormer and chimneys. Both house and barn roofs are plain steep gables, not broad gambrels, so silhouette identity is lost. White clapboard is right. Assumptive L footprint converges but remains complex.
Regression/detail pass: window regularity and silhouette details (chimneys, dormers, tower/pergola/gambrel/Mansard as applicable) checked against NPS text/photos; identity scrutiny applied to assumptive matches flagged in README.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Ell/barn openings remain sparse versus house; verify complex L footprint junctions.
footprintProblem: complex
True gambrel profiles now define both house and right-angle barn (steep lower slope, break, shallow upper, profiled ends), replacing identity-erasing steep gables. Enclosed verandah, projecting bay, balconied dormer and brick chimneys retained/regular. Improvement from prior 3.00, no regression; passes despite complex footprint.
