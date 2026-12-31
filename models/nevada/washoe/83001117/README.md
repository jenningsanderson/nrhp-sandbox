---
nrhp_ref: 83001117
name: Graham, William J., House
state: nevada
county: washoe
city: Reno
address: 548 California Ave.
gers_id: 54599754-759f-4890-8da1-e12b6186ba90
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.818455625
lat: 39.51981500833333
eave_height_m: 4.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001117.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001117.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001117
anchor:
  lon: -119.818455625
  lat: 39.51981500833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a50cc11660f45dc027e0320285c2434076711b0d60f45dc00667f0f78bc24340347ff1b160f45dc0006201028cc24340939e33b360f45dc089038d3e8bc2434069c0c52f61f45dc07df9ae528bc243402198fe8062f45dc0cbf21a608bc243405d3d827662f45dc0e34e8ea78ac243407a9b487a62f45dc0e99b340d8ac24340b03bdd7962f45dc049ec246c89c24340ebf7698162f45dc0f00280be88c24340e5f27a8b62f45dc0033862d284c24340c2da183b61f45dc0dae6c6f484c24340a50cc11660f45dc027e0320285c24340
  bbox:
  - -119.8185147
  - 39.5196784
  - -119.8183625
  - 39.5198977
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001117 — Graham, William J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1928 Tudor Revival, 82 ft long x 30 ft wide + attached garage, brick with half-timbered stucco gables (two north, three west, one south), wood shingle roof, leaded windows, eyebrow window Gordon Ave facade, two brick chimneys, L-shaped front porch with gable covers (Section 7; photo north facade California Ave).

Cache: `cache-tranche2-5b/83001117-Text.pdf`, `83001117-Photos.pdf`, `83001117-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top by distance: 7.4 m, score 32.6, 285 m2 vs 82x30 ft + garage. Anchor = footprint ring vertex-mean (-119.8184556, 39.5198150),
never the NRHP point. Footprint 285 m2, score 32.6, dist 7.4 m,
Overture name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 5 front bays, 3 side/rear bays, 1 floor(s),
   rect openings, features ['gables_front2', 'chimney2', 'porch'].
3. Materials/refinement: palette/texture (brick), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 4.8 m, total 7.6 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 5.229184627532959 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3/3/3/3/3 = 3.00 HELD. Largest discrepancy: 12.9x23.3 block vs 82x30ft; half-timber gables, eyebrow window, garage, L porch weak; generic quoins/brackets.
Fix: Narrow 9.5x25m + attached garage, half-timbered stucco gable panels/strips, eyebrow window, L porch with gable covers, leaded regular windows.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
