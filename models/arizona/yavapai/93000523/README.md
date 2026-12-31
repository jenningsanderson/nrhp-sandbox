---
nrhp_ref: '93000523'
name: Sycamore Ranger Station
state: arizona
county: yavapai
city: Camp Verde
address: Forest Rd. 68F SW of Camp Verde, Prescott NF
gers_id: dd6f7308-5def-4bc0-8528-f113b5088391
overture_version: 2
status: held
held_reason: 'identity_held: name-convergence match beyond 25m'
lon: -111.97003103333333
lat: 34.351783866666665
eave_height_m: 3.2
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000523.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000523.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000523
sculpt: sculpt.py
anchor:
  lon: -111.97003103333333
  lat: 34.351783866666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e9d2bf2415fe5bc06045fc79092d4140cb40af8916fe5bc079799510072d414096d4642115fe5bc0e0d4acd8042d41406d13382314fe5bc086f93c90062d4140ae8cfcb014fe5bc0c1c93670072d4140f6df394a14fe5bc002710d22082d4140e9d2bf2415fe5bc06045fc79092d4140
  bbox:
  - -111.9701256
  - 34.3517104
  - -111.9699791
  - 34.3518517
publishable: false
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: name-convergence match beyond 25m'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000523 — Sycamore Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1940 Sycamore Ranger Station residence (CCC, plan B-8102): rectangular frame house, horizontal weatherboard siding, concrete foundation, gabled asphalt roof, two projecting porches front and rear, 2 bedrooms/living/kitchen/bath. Photo p.1 viewed: white weatherboard, screened front porch along long side, one chimney.

## Match decision

Chosen GERS `dd6f7308-5def-4bc0-8528-f113b5088391` v2, score 18.2, dist 36.6 m,
area 108.9 m², sources OpenStreetMap, Microsoft ML Buildings. named candidate 'Sycamore Cabin' 36.6m, 109m2, name+size convergence over nearer unnamed 118m2 candidate; L outline includes porch projection.
Margin vs next listed candidate score: 8.6. Anchor = footprint ring
vertex-mean (-111.97003103333333, 34.351783866666665), never the NRHP point [-111.96973325599998, 34.35206642500003].
Identity flag: awaiting judge; identity_held: name-convergence match beyond 25m.

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at 46°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

Heights eave 3.2 m / total 5.3 m from nomination
stories/dimensions and photo proportion. Palette wall [0.93, 0.91, 0.86, 1], roof
[0.36, 0.34, 0.32, 1], accent [0.25, 0.28, 0.24, 1], texture clapboard — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 93000523

Scores: 4/3.5/4/4.5/3 = 3.80
Verdict: PASS
Largest discrepancy: identity rests on the named 'Sycamore Cabin' footprint 36.6 m away, and the screened front porch is modelled as open columns/rail
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: Rectangular white weatherboard house, gabled roof, long front porch, rear projecting porch and single chimney match photo/text; clapboard palette correct. Openings are regular though sparse on gable ends.

Regression/detail check: No invented dormer/signage; chimney count correct, windows regular. Screened-porch simplification is a detail loss, not added complexity.
