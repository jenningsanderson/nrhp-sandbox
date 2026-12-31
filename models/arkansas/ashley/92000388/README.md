---
nrhp_ref: '92000388'
name: First United Methodist Church
state: arkansas
county: ashley
city: Hamburg
address: 204 S. Main
gers_id: 1acd2fff-b0de-4390-8426-48e2d8054585
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.79806774
lat: 33.22484008
eave_height_m: 8.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000388.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000388.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000388
sculpt: sculpt.py
anchor:
  lon: -91.79806774
  lat: 33.22484008
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d21dc4ce14f356c0d90af54fcb9c4040b2231f0519f356c098a59d9acb9c4040a647533d19f356c073d476b8c29c40406c27a5fb14f356c0b439ce6dc29c404078488cf914f356c0d20ac2cbc29c4040c279275511f356c00e6b2a8bc29c4040bc46263b11f356c01dde18a7c69c40408103ff0010f356c000694991c69c4040fe69fef30ff356c087a2409fc89c4040ce86a17a10f356c0829d51a9c89c4040632f6f6910f356c0e542e55fcb9c4040de3eabcc14f356c0f7dbe8adcb9c4040d21dc4ce14f356c0d90af54fcb9c4040
  bbox:
  - -91.7984155
  - 33.2246835
  - -91.7978487
  - 33.2249658
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000388 — First United Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo plates in Text PDF viewed; separate Photos PDF is a not-digitized placeholder)

1910 Gothic Revival single-story brick sanctuary on raised basement, red/buff brick, composition sloping + built-up flat roofs, two square crenelated east towers (smaller south entrance tower 3 lancets over pointed-arch double door; north belfry tower louvered lancets in buff panels, double door, concrete stair), recessed gable central pointed stained window, buttresses stone offsets, north monumental tripartite stained window + smaller 45-degree west tower, south stained bays buttresses, chimney west of south gable. Sympathetic two-story brick addition wraps west/south (1950 rear), 6/6 windows, pointed-arch east door. Photos viewed east + north. Photos PDF placeholder; plates in Text viewed.

## Match decision

Chosen GERS `1acd2fff-b0de-4390-8426-48e2d8054585` v4, score 90.0, dist 0.0 m,
area 1432.5 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, area 1432.5m2, margin 90; footprint is whole sanctuary+addition complex (52.8x31.2m), flagged merged/complex; model masses both documented parts within it.
Anchor = footprint ring vertex-mean (-91.79806774, 33.22484008), never the NRHP point [-91.79787226099995, 33.22482171900003].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination (see sculpt.py `massing`).
2. Openings/features: bay rhythm, doors/windows, porch/tower/chimneys per Section 7/photos (`openings`).
3. Refinement: rails, dormers, bands, steps, documented silhouette details (`refine`).

Heights eave 8.0 m / total 12.0 m from story count and photo proportion.
Palette WALL [0.48, 0.25, 0.2, 1] ROOF [0.3, 0.29, 0.28, 1] ACCENT [0.45, 0.55, 0.62, 1] texture brick, from documented materials (B/W photos; colour inferred where nomination silent, flagged).
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photo plates were sufficient for form; no signage lettering modelled.

## Judge reviews

# Judge — 92000388 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: recessed gable central pointed stained window, north monumental tripartite window and buttressed stained bays do not read; flat-roofed addition dominates the sanctuary
footprintProblem: complex

Two crenelated east towers (entrance and belfry), smaller west tower, brick palette and sanctuary+addition masses are present within the whole-complex footprint. Openings are small/sparse, lancets/louvers and stone buttress offsets simplified, chimney weak. Regression/detail: tower crenellation present, window rhythm irregular/sparse versus documented bays, no signage/dormer; complex footprint is documented addition, not wrong building.
