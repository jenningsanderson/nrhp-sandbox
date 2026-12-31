---
nrhp_ref: '86002164'
name: UVX Smelter Operations Complex
state: arizona
county: yavapai
city: Cottonwood
address: 361 S. Willard
gers_id: e4b9ffd5-d9a6-4178-b5e6-89c97152f668
overture_version: 3
status: held
held_reason: 'identity_held: complex of 4, footprint larger than 50x30ft form A (verandah
  included)'
lon: -112.026558425
lat: 34.73248195
eave_height_m: 6.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002164
sculpt: sculpt.py
anchor:
  lon: -112.026558425
  lat: 34.73248195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007659a725b1015cc0136ae10dc45d41408cba7b25b5015cc048f36cfbc35d41401a5e5a1eb5015cc0f7be02e2bf5d4140cf5cf11eb1015cc0c23577f4bf5d41407659a725b1015cc0136ae10dc45d4140
  bbox:
  - -112.0266813
  - 34.7324183
  - -112.0264356
  - 34.7325456
publishable: false
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: complex of 4, footprint larger than 50x30ft form A
    (verandah included)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002164 — UVX Smelter Operations Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1920 UVX Smelter Operations Offices (form A of 4-building complex): 2-story Panel Brick Commercial, flat roof, parapet with corbelled cornice and engaged columns, 1/1 wood double-hung windows, central double wood doors with plate glass, open verandah porch partially enclosed. Photo p.1 viewed: wraparound ground-floor colonnade/verandah with setback upper brick block.

## Match decision

Chosen GERS `e4b9ffd5-d9a6-4178-b5e6-89c97152f668` v3, score 33.8, dist 6.2 m,
area 308.8 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 33.8, 6.2m, 309m2, margin 2.4 over small 56m2 neighbour; size/height (6.3m) fit 2-story office A among the four forms; assumptive complex match.
Margin vs next listed candidate score: 2.4. Anchor = footprint ring
vertex-mean (-112.026558425, 34.73248195), never the NRHP point [-112.02669426999995, 34.73259862000003].
Identity flag: awaiting judge; identity_held: complex of 4, footprint larger than 50x30ft form A (verandah included).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at 0°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

Heights eave 6.8 m / total 7.4 m from nomination
stories/dimensions and photo proportion. Palette wall [0.52, 0.27, 0.2, 1], roof
[0.28, 0.26, 0.24, 1], accent [0.88, 0.82, 0.7, 1], texture brick — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 86002164

Scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: footprint is a 4-building complex outline larger than the 50x30 ft form-A office, so identity/plan remain assumptive
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: Two-storey setback upper block, wraparound verandah colonnade, parapet/cornice band, engaged piers and central door match photo and Section 7 well. Bay rhythm on both floors is regular; brick palette correct.

Regression/detail check: No window irregularity or invented silhouette detail; verandah columns and parapet are evidence-based. Rear/side rhythm is inferred but regular.
