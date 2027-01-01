---
nrhp_ref: 83001332
name: Foidel Canyon School
state: colorado
county: routt
city: Oak Creek
address: NW of Oak Creek
gers_id: 763dccc7-243e-4c62-8e30-98661c58610e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.05559
lat: 40.3564905
eave_height_m: 3.5
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001332
sculpt: sculpt.py
anchor:
  lon: -107.05559
  lat: 40.3564905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000087C3D2C08FC35AC02522FC8BA02D4440823AE5D18DC35AC02522FC8BA02D4440823AE5D18DC35AC089B3226AA22D444087C3D2C08FC35AC089B3226AA22D444087C3D2C08FC35AC02522FC8BA02D4440
  bbox:
  - -107.055649
  - 40.356462
  - -107.055531
  - 40.356519
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001332 — Foidel Canyon School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: one-story rectangular ~25x35ft schoolhouse faces south, uncoursed stone rubble foundation, gable roof eave returns galvanized raised-seam metal, partially enclosed belfry above entrance gable roof square posts (bell gone), red brick chimney behind, full-width shed porch square posts, white clapboard, central paneled door transom 4/4 windows sides 8/8.

## Match decision

assumptive nearest: score26.8 dist13.2m, 63m2/10.0x6.3m vs documented 81m2 10.7x7.6m — close; 14m2 candidate is shed-scale rejected. Flagged assumptive.
Chosen GERS `763dccc7-243e-4c62-8e30-98661c58610e` v4, score 26.8, dist 13.2 m,
area 63 m², margin 10.4, sources Microsoft ML Buildings, Overture height None, name None, evidence ['dist 13.2m'].
Anchor = footprint ring vertex-mean (-107.05559, 40.3564905), never the NRHP point [-107.05550336399995, 40.35663580700003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.0×6.3 m block (u at 0.0°, front +v), gable_v roof, 1 story.
2. Openings/features: 3 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.5 m / total 6.1 m — one-story school+belfry/photo.
Gaps/inference: teacherage/shed not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 83001332 Foidel Canyon School (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3.5/2.5/3.5/3.5 = 3.30
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: partially enclosed belfry above entrance absent (chimney only silhouette token) and full-width shed porch reduced to side token; tall windows/gable otherwise match
footprintProblem: none — assumptive match
