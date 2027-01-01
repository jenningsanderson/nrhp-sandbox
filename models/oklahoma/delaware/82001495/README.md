---
nrhp_ref: '82001495'
name: Corey House/Hotel
state: oklahoma
county: delaware
city: Grove
address: N. Main at 2nd St.
gers_id: 8279bb7e-b919-4c0d-8eb8-210ea018a9dc
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest match, two-building property;
  awaiting independent judge'
lon: -94.76960355
lat: 36.5941663
eave_height_m: 5.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001495.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001495.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001495
sculpt: sculpt.py
anchor:
  lon: -94.76960355
  lat: 36.5941663
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004fe78a5242b157c0165344e10e4c42400e0f064342b157c04da088450c4c4240092af40b40b157c08e8f16670c4c42404a02791b40b157c05842d2020f4c42404fe78a5242b157c0165344e10e4c4240
  bbox:
  - -94.769673
  - 36.5941245
  - -94.7695341
  - 36.5942081
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest match, two-building
    property; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001495 — Corey House/Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Corey House 1899 (28x39ft) and Corey Hotel 1909 (approx 21x36ft), three feet to the south, both two-story frame, lapsiding, gingerbreaded porch ties them together on east, stairs faced center front door in both, original COREY HOTEL sign. Photos 1-4 viewed: front (E) from NE, narrow passage between structures, steep gable roofs with front cross-gable dormers, east porch on turned posts, chimneys.

## Match decision

Chosen GERS `8279bb7e-b919-4c0d-8eb8-210ea018a9dc` v4, score 24.2, dist 15.8 m,
area 106.5 m², sources Microsoft ML Buildings. nearest cand0 15.8m score24.2 (<=25m, N Main at 2nd) 12.1x8.8m=house; cand1 22.2m score17.8 10.9x8.2m immediately south=hotel; both modelled as one property, primary GERS house, identity_held. Cand2 1196m2 rejected as merged block.
Anchor = footprint ring vertex-mean (-94.76960355, 36.59416630), never the NRHP point
(-94.76938280699994, 36.59427607900005).
Additional footprint (same property): `90aedc57-45db-4f21-90a2-5590faadc357` v4 score17.8 dist22.2m area89.3m2

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°, see sculpt.py),
   roof/tower massing per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (inferred items flagged in Evidence/sculpt.py comments).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign bands as
   documented; lettering not modelled.

Heights eave 5.4 m / total 8.8 m from nomination storeys/dimensions and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.9, 0.87, 0.8, 1] ROOF [0.34, 0.32, 0.3, 1]
ACCENT [0.2, 0.22, 0.25, 1] texture clapboard. Gaps/inference are flagged in held_reason and
Evidence above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient except where substitute/not-digitized
evidence is explicitly flagged.

## Stage 5 fix
Addressed judge's largest discrepancy (see JUDGE.md); saved `rounds/stage-5.gltf`, regression-checked vs stage-3 (no added complexity without evidence; footprint/identity caveats unchanged where noted). Awaiting independent re-judge.

## Judge reviews

# Judge review - 82001495 (independent judge, ok2-3/4, separate from sculptor)

Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: gingerbread porch detail, front cross-gable dormers and COREY HOTEL sign do not read
footprintProblem: complex

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

Two two-story frame houses/hotel with steep gables and shared east porch on posts correctly modelled as one property (primary GERS house, hotel south). Lapsiding colour flat, dormers/turned posts/signage weak. Identity_held assumptive. Regression/detail: openings regular, chimneys present; porch is plain slab vs documented gingerbread.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. East porch and cross-gable dormers now read; two-building identity_held and mean below bar.
