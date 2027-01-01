---
nrhp_ref: '80003254'
name: Ralls, Joe, House
state: oklahoma
county: atoka
city: Atoka
address: 303 S. Pennsylvania St.
gers_id: 0a650cc7-fea1-4a39-ab5d-6781be75a6ad
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held nearest 27.8m, size convergence
  only
lon: -96.12566665
lat: 34.38324305
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003254
sculpt: sculpt.py
anchor:
  lon: -96.12566665
  lat: 34.38324305
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b86d84ea0b0858c0f276291a10314140234fed670c0858c0889e94490d3141409c8bbfed090858c065b4441d0c31414031aa5670090858c0cf8cd9ed0e314140b86d84ea0b0858c0f276291a10314140
  bbox:
  - -96.1257572
  - 34.3831822
  - -96.1255761
  - 34.3833039
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held nearest 27.8m, size convergence
    only
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003254 — Ralls, Joe, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): regular cottage windows with stained-glass upper lights all elevations, tower windows two faces, fish-scale gable panels, porch trim brackets, open porch, dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/2/3/3/2 = 2.6, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (front facing west, tower detail). Joe Ralls House single-storey midwestern Victorian cottage approx 30x35ft, native stone foundation, pine/asbestos shingle siding, multi-gables with fish-scale shingles, front porch carpenter-gothic trim, two-storey Queen Anne tower with pyramidal roof, stained-glass upper lights first-storey and tower windows, concrete porch east front, screened back porch SW.

## Match decision

Chosen GERS `0a650cc7-fea1-4a39-ab5d-6781be75a6ad` v4, score 12.2, dist 27.8 m,
area 142.8 m², sources Microsoft ML Buildings. nearest score 12.2 dist 27.8m area 143m2 9.9x14.4m vs documented 9.1x10.7m+porch/tower; size convergence, identity_held (fails 25m rule, flagged). West 63m2 candidate rejected too small.
Anchor = footprint ring vertex-mean (-96.12566665, 34.38324305), never the NRHP point
(-96.12580674599997, 34.382968181000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -16°,
   u -5.0..5.0 m, v -7.2..7.2 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 4.2 m / total 7.4 m from nomination form and photo
proportion. Palette WALL [0.88, 0.84, 0.76, 1] / ROOF [0.4, 0.36, 0.32, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture clapboard. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 80003254 Ralls, Joe, House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: identity fails 25m rule (score 12.2, 27.8m, size convergence only); carpenter-gothic porch trim, fish-scale gables and stained-glass lights barely read
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Victorian cottage with multi-gables and two-storey Queen Anne tower/pyramidal roof present in form, but wrong-building risk dominates.
Regression/detail check: Tower pyramidal roof correct, windows regular sparse, no spurious chimney/dormers.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: identity fails 25m rule (score 12.2, 27.8m, size convergence only); carpenter-gothic porch trim, fish-scale gables and stained-glass lights barely read
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): regular cottage windows with stained-glass upper lights all elevations, tower windows two faces, fish-scale gable panels, porch trim brackets, open porch, dark glass; addressing j…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
