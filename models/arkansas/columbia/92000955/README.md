---
nrhp_ref: '92000955'
name: Couch--Marshall House
state: arkansas
county: columbia
city: Magnolia
address: 505 W. Monroe St.
gers_id: e396dd24-9f42-437f-965e-34a799b0fa51
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -93.2449695
lat: 33.26561289
eave_height_m: 6.9
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000955.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000955.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000955
sculpt: sculpt.py
anchor:
  lon: -93.2449695
  lat: 33.26561289
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000019219793ab4f57c0649126de01a2404077be9f1aaf4f57c0db37521102a24040e81ac121af4f57c02f6af7ab00a240408a7db89aab4f57c04d83a27900a2404019219793ab4f57c0649126de01a24040
  bbox:
  - -93.2450642
  - 33.2655415
  - -93.2448472
  - 33.2656881
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000955 — Couch--Marshall House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; embedded nomination photos viewed where present)

Couch-Marshall House: two-storey wood-frame Plain Traditional/Queen Anne Revival, irregular rambling plan from Greek Revival cottage, combination hipped/gable composition-shingle roof, weatherboard + novelty siding, brick piers infilled concrete block, four brick chimney flues, north shed-roof wrap-around porch with turned posts and four-sided NE hipped projection, tall steep wall dormers north/east, 1/1 sash, c.1920 Craftsman SE addition with 3/1 window banks. Section 7 + embedded porch/window photos viewed. Photos PDF in cache is an invalid placeholder for this tranche;
evidence is the Text PDF (Section 7 + embedded photo pages). Mapillary not used.

## Match decision

Point-in-footprint strip e396dd24 (90.0, 94.4m2, 20.2x5.4m) plus parallel south strip f22fc709 (30.3, 9.7m, 51.9m2) are ML-split fragments of one house; combined bbox 20.2x16.3m used, primary GERS e396dd24. Identity_held/footprint split flagged; west 206.9m2 neighbour rejected as separate house.
Chosen GERS `e396dd24-9f42-437f-965e-34a799b0fa51` v4, area 94.4 m².
Anchor = footprint ring vertex-mean (-93.2449695, 33.26561289), never the NRHP point
(-93.24496772099997, 33.26566778500006). Frame u at 0°, 20.2×16.2 m footprint bbox
(centre offset u1.28/v0.21 m from anchor, folded into frame transform).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows, porch/portico/dormers as documented.
3. Refinement: bands/cornices, chimneys, columns, steps, signage band
   (lettering not modelled) as documented.

Heights eave 6.9 m / total 9.8 m from storey count and photo
proportion. Palette wall [0.87, 0.84, 0.76, 1] roof [0.38, 0.34, 0.32, 1] accent [0.18, 0.22, 0.28, 1],
texture clapboard. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge — 92000955 Couch--Marshall House

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: openings on all bbox faces float off the inset rambling-plan walls; the Overture footprint is split into two strips and the combined bbox is modelled instead of the house outline
footprintProblem: complex

Identity: identity_held: split footprint, primary e396dd24-9f42-437f-965e-34a799b0fa51 plus parallel strip f22fc709-37f2-4dfc-a79d-917674a17a6c.

Critique: Two-storey weatherboard massing with hip/gable combination, SE Craftsman addition, north wrap porch columns, tall wall dormers north/east and four chimney flues match Section 7 in concept. Novelty siding/turned posts/NE hipped porch projection are simplified. Regression/detail: window rhythm regular, dormer/chimney counts documented, no signage invented.
