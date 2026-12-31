---
nrhp_ref: '94001340'
name: Garrett Whiteside Hall
state: arkansas
county: howard
city: Nashville
address: Jct. of N. Third Ave. and Lockesburg St., SW corner
gers_id: 383b5f0c-29fe-4678-b460-200500c29d3f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.84991596
lat: 33.95024078
eave_height_m: 5.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001340
sculpt: sculpt.py
anchor:
  lon: -93.84991596
  lat: 33.95024078
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000adb36b8c677657c08ee0eb10a4f94040a1a6f166687657c0769e1d15a4f940403c82c06f687657c0379325299ff94040a1a98da0677657c04fd5f3249ff940409588a6a2677657c08bf3dce79df940407a6d3656627657c086c0dbcd9df9404092af0452627657c06cba545ba0f94040923cd7f7617657c0433ba759a0f940403f3e7cf4617657c0123b095ba2f940401b37eb42627657c03cbab65ca2f9404069194e3e627657c01ddd5218a5f940408434be8a677657c023105432a5f94040adb36b8c677657c08ee0eb10a4f94040
  bbox:
  - -93.8501243
  - 33.9501283
  - -93.8497287
  - 33.9503539
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001340 — Garrett Whiteside Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Garrett Whiteside Hall (1940 NYA gymnasium): single-story frame, Plain Traditional/minimal Colonial, weatherboard, concrete foundation, rectangular plan, distinctive rounded (bowstring-truss) roof with roll roofing; east front full-height wall + single-story shed projection almost full facade length (stepped out ~10 ft, ~20 ft extension), upper front 3 windows (central rectangular, flanking 30-60-90 triangular), single + double entrances with flanking windows; central rear (west) rounded-roof projection/stage; N/S sides two rows of six symmetrically placed windows (upper larger), originally 2/2. Section 7 read.

## Match decision

Chosen GERS `383b5f0c-29fe-4678-b460-200500c29d3f` v4, score 90.0, dist 0.0 m,
area 825.1 m², sources Microsoft ML Buildings.
score 90.0 point-in-footprint, area 825.1 m2, margin 74.5; 36.4x24.6 m gym footprint. Identity confident.
Anchor = footprint ring vertex-mean (-93.84991596, 33.95024078), never the NRHP point
(-93.84992129799997, 33.95026691600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.4×24.6 m frame (u at -0.7°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: porch/chimney/bands/signage/identity features as documented.

Heights eave 5.2 m / total 9.2 m from nomination form and photo
proportion. Palette wall [0.88, 0.85, 0.78, 1], roof [0.55, 0.52, 0.48, 1], accent [0.35, 0.32, 0.28, 1], texture clapboard.
Gaps/inference: Barrel roof approximated in 8 strips; triangular front windows simplified to rectangles; boarded windows shown as openings per original design. Mapillary not used — NPS text/photo pages sufficient.

## Judge reviews

# Judge — 94001340 Garrett Whiteside Hall

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: upper front windows float on the bbox east plane above/in front of the shed projection instead of on the gym end wall, and triangular windows are rectangles
footprintProblem: none

Identity: definite: score 90 point-in-footprint, 383b5f0c-29fe-4678-b460-200500c29d3f.

Critique: Bowstring/barrel roof in strips, east shed projection with stepped centre, rear stage projection, and N/S two rows of six windows capture the 1940 gymnasium identity. Boarded windows shown as original openings. Regression/detail: side rhythm strongly regular, no invented chimneys/dormers/signage; barrel silhouette correct.
