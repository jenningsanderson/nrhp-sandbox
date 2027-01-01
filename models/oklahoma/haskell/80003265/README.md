---
nrhp_ref: '80003265'
name: McCurtain, Edmund, House
state: oklahoma
county: haskell
city: Kinta
address: NE of Kinta
gers_id: 99965885-4c6c-462f-9b04-ca30576e14f4
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.16238428
lat: 35.12874993
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003265.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003265.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003265
sculpt: sculpt.py
anchor:
  lon: -95.16238428
  lat: 35.12874993
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c75dceb664ca57c061b5e8537d904140fc146cc864ca57c0500eb0a07a904140d880087165ca57c074886eac7a90414091ba9d7d65ca57c069fa91c778904140158b845b63ca57c03f4dd2a1789041405c3ae63c63ca57c05b82e7397d904140c75dceb664ca57c061b5e8537d904140
  bbox:
  - -95.1624445
  - 35.1286814
  - -95.162307
  - 35.1288247
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003265 — McCurtain, Edmund, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok2-4)

Post-Civil War Edmund McCurtain house: unpainted clapboard, cut nails, small wooden porch with wood-shingled hipped roof, tin hipped main roof with cross gable east-west along back/south, single central stone chimney, numerous double-hung sash windows all around, screen doors north and south (south with sidelights/transom), portions removed from west side. Photos 1-3 viewed (back/side/front).

## Match decision

Chosen GERS `99965885-4c6c-462f-9b04-ca30576e14f4` v4, score 34.9, dist 5.1 m,
area 150.7 m², sources Microsoft ML Buildings. score 34.9, dist 5.1 m, area 150.7 m2, margin 34.9 over next candidate; irregular footprint consistent with altered/partially removed house.
Anchor = footprint ring vertex-mean (-95.16238428, 35.12874993), never the NRHP point
(-95.16228014299998, 35.12864477800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.5×11.9 m on footprint axes
   (u at 87.5°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: parapets/bands, chimneys, porch/canopy/sign bands as documented;
   lettering not modelled.

Heights eave 3.2 m / total 5.6 m from nomination dimensions and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient for this building.

## Stage 5 fix
Addressed judge's largest discrepancy (see JUDGE.md); saved `rounds/stage-5.gltf`, regression-checked vs stage-3 (no added complexity without evidence; footprint/identity caveats unchanged where noted). Awaiting independent re-judge.

## Judge reviews

# Judge review - 80003265 (independent judge, ok2-3/4, separate from sculptor)

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: small hipped-roof porch, cross gable and numerous sash windows are weak/sparse
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

Clapboard house, tin hipped roof, central stone chimney and irregular footprint (score 34.9, 5.1m) plausible. Render openings too few for 'numerous windows all around', porch/screen doors/sidelights illegible, front orientation inferred. Regression/detail: windows regular where present; no invented dormers.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Clapboard/hipped roof/chimney read; porch, cross gable and sash rhythm still weak/sparse.
