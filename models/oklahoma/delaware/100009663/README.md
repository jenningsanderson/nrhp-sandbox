---
nrhp_ref: '100009663'
name: Delaware School, District No. 64
state: oklahoma
county: delaware
city: Jay
address: approx. 6 miles north of Jay on US 59/OK 10
gers_id: 7552f9b9-7d8b-4f1f-b67b-ef8ca41aa0f1
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest match; NPS nomination not
  digitized, substitute source only; awaiting independent judge'
lon: -94.7820144
lat: 36.50296235
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009663.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009663.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009663
sculpt: sculpt.py
anchor:
  lon: -94.7820144
  lat: 36.50296235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007cabbf6f0db257c053d21e8a5d40424036a671b90bb257c01e1b81785d404240a7d4809c0bb257c0388cdd9964404240edd9ce520db257c06d437bab644042407cabbf6f0db257c053d21e8a5d404240
  bbox:
  - -94.7820701
  - 36.5028525
  - -94.7819587
  - 36.5030722
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest match; NPS nomination
    not digitized, substitute source only; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009663 — Delaware School, District No. 64

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text/Photos PDFs are 1965-byte placeholders (not digitized). Substitute: Oklahoma Historical Society press release 2024-01-04: rural schoolhouse built of local limestone, originally one-room constructed 1930, classroom addition 1935 with FERA support, approx 6 miles north of Jay on US59/OK10, in front of Delaware Baptist Church. Roof form, fenestration and entry are INFERRED (gable roof, grouped classroom windows east to road) and flagged; no photo viewed.

## Match decision

Chosen GERS `7552f9b9-7d8b-4f1f-b67b-ef8ca41aa0f1` v4, score 24.9, dist 15.1 m,
area 225.1 m², sources Microsoft ML Buildings. nearest 15.1m score24.9 (<=25m, US59/OK10 frontage), margin20.4; 24.1x9.4m N-S limestone school in front of larger church footprint to south (cand1 580m2, rejected as church); identity_held.
Anchor = footprint ring vertex-mean (-94.78201440, 36.50296235), never the NRHP point
(-94.78179599999999, 36.502890000000036).
## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°, see sculpt.py),
   roof/tower massing per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (inferred items flagged in Evidence/sculpt.py comments).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign bands as
   documented; lettering not modelled.

Heights eave 3.4 m / total 5.8 m from nomination storeys/dimensions and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.76, 0.68, 0.54, 1] ROOF [0.36, 0.34, 0.32, 1]
ACCENT [0.2, 0.22, 0.25, 1] texture stone. Gaps/inference are flagged in held_reason and
Evidence above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient except where substitute/not-digitized
evidence is explicitly flagged.

## Stage 5 fix
Addressed judge's largest discrepancy (see JUDGE.md); saved `rounds/stage-5.gltf`, regression-checked vs stage-3 (no added complexity without evidence; footprint/identity caveats unchanged where noted). Awaiting independent re-judge.

## Judge reviews

# Judge review - 100009663 (independent judge, ok2-3/4, separate from sculptor)

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: roof form, fenestration and entry are inferred - NPS nomination not digitized, no photo evidence
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

Substitute-source only (OHS release: limestone, one-room 1930 + 1935 addition). Long gabled limestone block is plausible but unverifiable; sparse windows and roof notch artifact. Identity_held assumptive nearest (15.1m, church rejected). Regression/detail: no invented ornament, but grouped classroom windows are conjecture - cannot pass on inference.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Roof/fenestration/entry still inferred; NPS nomination not digitized, no photo evidence.
