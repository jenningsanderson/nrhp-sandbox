---
nrhp_ref: '88001420'
name: Snow School
state: oklahoma
county: pushmataha
city: Snow
address: US 271
gers_id: c4e9291b-659e-4db3-865e-e83317c7728d
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: candidate named
  Snow Post Office, footprint wider than nomination'
lon: -95.41271722
lat: 34.3969858
eave_height_m: 3.6
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001420.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001420.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001420
sculpt: sculpt.py
anchor:
  lon: -95.41271722
  lat: 34.3969858
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006b4b789d68da57c0401361c3d332414094652daa6ada57c09fd3e242d432414028f4554d6bda57c0b5e62219cd324140ca390c4169da57c05626a199cc3241406b4b789d68da57c0401361c3d3324140
  bbox:
  - -95.4127992
  - 34.3968689
  - -95.4126352
  - 34.3971027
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
    noted, iteration continues; awaiting independent judge; identity_held: candidate
    named Snow Post Office, footprint wider than nomination'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001420 — Snow School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok2-4)

1936-37 Snow School: single story rectangular 27x75 ft with offset, cut/roughly coursed native sandstone, beaded mortar, composition-shingle hipped roof with central gable over recessed two-door front entryway, classroom wood sash windows on concrete sills reaching eaves, SNOW sign over entry. Photos 156-A/156-B viewed (rear window groups, stone buttress/ramp).

## Match decision

Chosen GERS `c4e9291b-659e-4db3-865e-e83317c7728d` v3, score 39.0, dist 14.0 m,
area 283.6 m², sources OpenStreetMap, Microsoft ML Buildings. score 39.0, dist 14.0 m, area 283.6 m2, margin 14.8; footprint 11.6x24.4 m vs nomination 8.2x22.9 m and candidate named 'Snow Post Office' -- identity_held (possible reuse/offset).
Anchor = footprint ring vertex-mean (-95.41271722, 34.39698580), never the NRHP point
(-95.41261203199997, 34.39675349200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.4×11.6 m on footprint axes
   (u at 81.6°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: parapets/bands, chimneys, porch/canopy/sign bands as documented;
   lettering not modelled.

Heights eave 3.6 m / total 5.5 m from nomination dimensions and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient for this building.

## Stage 5 fix
Addressed judge's largest discrepancy (see JUDGE.md); saved `rounds/stage-5.gltf`, regression-checked vs stage-3 (no added complexity without evidence; footprint/identity caveats unchanged where noted). Awaiting independent re-judge.

## Judge reviews

# Judge review - 88001420 (independent judge, ok2-3/4, separate from sculptor)

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint 11.6m wide vs 27ft/8.2m nomination and candidate named Snow Post Office
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

Long sandstone school, hipped roof, classroom window groups and entry offset present; central entry gable and SNOW sign weak. Identity_held possible reuse/offset. Regression/detail: windows regular/grouped as photos; buttress/ramp not legible.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. 27ft width spec now modelled; 11.6m-wide footprint named Snow Post Office root mismatch remains (too-big).
