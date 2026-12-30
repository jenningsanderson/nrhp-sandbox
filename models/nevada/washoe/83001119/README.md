---
nrhp_ref: 83001119
name: Levy House
state: nevada
county: washoe
city: Reno
address: 111-121 California Ave.
gers_id: c1372b91-3006-4a09-9ef9-c5496a044e86
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.8125381125
lat: 39.520388825
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001119
anchor:
  lon: -119.8125381125
  lat: 39.520388825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a1702cdefef35dc0b6ee8bf09bc243406b88e06efff35dc002c2e2cb9fc2434082035aba02f45dc05b559ba49ec24340b7eba52902f45dc0a5411bca9ac24340b8c02f3f01f45dc00ad9791b9bc24340ac71361d01f45dc0934cf3339ac243402a0c80a7fff35dc0b14bf9b59ac2434000bbe4c9fff35dc0bc97569e9bc24340a1702cdefef35dc0b6ee8bf09bc24340
  bbox:
  - -119.8126665
  - 39.5203309
  - -119.8124309
  - 39.5205016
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

# 83001119 — Levy House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 two-story wood-frame Classical/Colonial Revival, narrow clapboard, almost square, shallow angled side bays, hipped roof gabled dormers, bracketed eaves/dentil, two-story south entrance porch tall Ionic columns grouped by threes, pediment louvred oval vent, balcony turned balusters (Section 7; photo southeast elevation).

Cache: `cache-tranche2-5b/83001119-Text.pdf`, `83001119-Photos.pdf`, `83001119-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top by distance: 17.1 m, 262 m2. Anchor = footprint ring vertex-mean (-119.8125381, 39.5203888),
never the NRHP point. Footprint 262 m2, score 22.9, dist 17.1 m,
Overture name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 4 front bays, 3 side/rear bays, 2 floor(s),
   rect openings, features ['portico6p', 'dormers3', 'balcony', 'steps'].
3. Materials/refinement: palette/texture (clapboard), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.4 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 8.968478202819824 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3.5/3/3/3/3.5 = 3.20 HELD. Largest discrepancy: Portico columns evenly spaced not grouped by threes; angled side bays absent; pale windows on white wall; dormers clash pediment.
Fix: Columns grouped 3+3 with capitals, entablature/pediment/oval vent, angled side bays, dense balcony balusters, dark glass, dormers clear of pediment.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
