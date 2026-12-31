---
nrhp_ref: '93001101'
name: Womble District Administration House No. 1
state: arkansas
county: montgomery
city: Mt. Ida
address: US 270 N side, E of Mt. Ida
gers_id: e21e382d-ed91-4c1a-9362-4c22df63353a
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -93.60281547
lat: 34.53972755
eave_height_m: 4.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001101.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001101.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001101
sculpt: sculpt.py
anchor:
  lon: -93.60281547
  lat: 34.53972755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009bedc0ef956657c02578431a154541401f1acc15946657c08586b47c1345414067b5c01e936657c0e9876c7b16454140aee820f9946657c08979fb18184541409bedc0ef956657c02578431a15454140
  bbox:
  - -93.6029014
  - 34.5396572
  - -93.6027295
  - 34.5397979
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001101 — Womble District Administration House No. 1

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Womble District Administration House No. 1 (c.1940 CCC): 1.5-story rectangular frame house, continuous stone base, novelty siding, gable roof composition shingles; south one-bay central glass-enclosed porch with gabled roof running into main gable, louvered vent + board-and-batten pediment, flanking single 6/6 windows; east three 6/6 (two lower, one upper) + wall ladders; north rear screened T + two 6/6; west two 6/6; interior central brick chimney. Garage/storage outbuildings not modelled. Section 7 read.

## Match decision

Chosen GERS `e21e382d-ed91-4c1a-9362-4c22df63353a` v4, score 33.6, dist 6.4 m,
area 134.1 m², sources Microsoft ML Buildings.
score 33.6, dist 6.4 m, area 134.1 m2, margin 33.6; nearest <=25 m on US 270, assumptive identity_held.
Anchor = footprint ring vertex-mean (-93.60281547, 34.53972755), never the NRHP point
(-93.60272488299995, 34.53963244500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.8×11.5 m frame (u at -27.7°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: porch/chimney/bands/signage/identity features as documented.

Heights eave 4.6 m / total 7.2 m from nomination form and photo
proportion. Palette wall [0.9, 0.88, 0.82, 1], roof [0.45, 0.42, 0.4, 1], accent [0.35, 0.3, 0.25, 1], texture clapboard.
Gaps/inference: Identity assumptive; outbuildings excluded; colour inferred. Mapillary not used — NPS text/photo pages sufficient.

## Judge reviews

# Judge — 93001101 Womble District Administration House No. 1

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: identity is assumptive nearest-footprint; wall ladders, screened rear porch and novelty-siding/board-and-batten pediment detail are absent
footprintProblem: none

Identity: identity_held: nearest 6.4 m on US 270, e21e382d-ed91-4c1a-9362-4c22df63353a.

Critique: 1.5-storey gabled frame house, stone base, central glass-enclosed south porch with its own gable and arched vent, flanking 6/6 windows, east upper window, side/rear window counts and central brick chimney match Section 7. Colour inferred. Regression/detail: openings regular, chimney single/central, no invented dormers/signage.
