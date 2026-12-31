---
nrhp_ref: '02001673'
name: Crossett Post Office
state: arkansas
county: ashley
city: Crossett
address: 125 Main St.
gers_id: 9263ee62-eb61-4927-a527-182844c7a16f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.96109778
lat: 33.13412704
eave_height_m: 4.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001673.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001673.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001673
sculpt: sculpt.py
anchor:
  lon: -91.96109778
  lat: 33.13412704
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f72ae8ac85fd56c03088a3062e9140404b123a9e85fd56c0bc0dc57828914040f908466f82fd56c0030242902891404076864e7482fd56c0f04861832a914040d5a82caf81fd56c0028640892a914040d5a82caf81fd56c0a34ff5752a9140403bb9f0cd80fd56c04a4cab7c2a9140408eb74bd180fd56c02ba391cf2b9140409f1c058882fd56c07369fcc22b9140407cb94f8e82fd56c0777c201e2e914040f72ae8ac85fd56c03088a3062e914040
  bbox:
  - -91.9612839
  - 33.1340476
  - -91.9609866
  - 33.1342199
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 4.0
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

# 02001673 — Crossett Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence

1939-40 WPA one-story light-green stucco (full basement), International/Art Deco with Greek Revival references; square main block + rear T loading dock; west front: granite steps, limestone abutments with lamp posts, red-marble doorway surround, 65-pane tinted glass grid around entry, frieze lettering, pediment with copper ornament and flanking copper cornices, limestone base coping; large windows with limestone sills/marble accents on sides; south basement entry; east loading dock; metal gable roof on main section, flat built-up roof at rear. Section 7 read; photo pages in Text PDF viewed (Photos PDF is placeholder).

## Match decision

Chosen GERS `9263ee62-eb61-4927-a527-182844c7a16f` v4, score 39.3, dist 0.7 m,
area 377.5 m², sources Microsoft ML Buildings.
score 39.3, dist 0.7 m, area 377.5 m2, margin 22.8 over next candidate; outline = square main block west + narrow east dock strip, matching nomination plan. Identity confident.
Anchor = footprint ring vertex-mean (-91.96109778, 33.13412704), never the NRHP point
(-91.96103917899995, 33.13410232700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses per nomination plan (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows and identity features per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimney/signage detail as documented.

Heights eave 4.6 m / total 6.4 m from nomination form and
photo proportion. Palette wall [0.62, 0.72, 0.62, 1], roof [0.45, 0.52, 0.5, 1], accent [0.45, 0.18, 0.16, 1],
texture stucco. Gaps/inference: Lettering not modelled; glass grid simplified to large panels; pediment simplified.

## Judge reviews

# Judge — 02001673 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: west front reads as plain stucco wall with two glass panels, not the documented 65-pane tinted glass grid around a red-marble doorway under a lettered pediment with copper ornament
footprintProblem: none

Square main block, metal gable and low rear dock massing and light-green stucco/red-marble palette are right, and side large windows, limestone base/cornice, abutments/lamps and dock are present. But the identity front is under-modelled: pediment is a plain block with a small pyramid cap, frieze lettering absent, glass grid simplified to panels, and render shows sparse openings. Regression/detail: window rhythm regular but too sparse on sides; no signage lettering; copper cornice/pediment silhouette weak; no chimney/dormer expected.
