---
nrhp_ref: 100003671
name: Littleton Post Office
state: colorado
county: arapahoe
city: Littleton
address: 5753 S. Prince St.
gers_id: 7a805ae9-f814-4236-af4d-0d8b368c381e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.01660466000001
lat: 39.6129588
eave_height_m: 4.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003671.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003671.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003671
sculpt: sculpt.py
anchor:
  lon: -105.01660466000001
  lat: 39.6129588
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000B000000F95976D20C415AC0CD15EF117BCE4340E9A4AD0015415AC0D348F02B7BCE43405A01CF0715415AC047E867EA75CE4340A3128DA413415AC05E2A36E675CE4340B44F6CAA13415AC02B3D89BE71CE43408EB7F0170E415AC0F585EBAC71CE43402277C7180E415AC0EAF1D65471CE43403BEDDFAB0C415AC06D74CE4F71CE434035D1E7A30C415AC0E74FC01B77CE434076D77ED70C415AC07C0F971C77CE4340F95976D20C415AC0CD15EF117BCE4340
  bbox:
  - -105.0169086
  - 39.612833
  - -105.0163965
  - 39.6131339
publishable: false
footprint_problem: oversize-merged
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003671 — Littleton Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized (text-only))

Section 7 read, Photos PDF placeholder (text-only): 1939 one-story red-brown brick Colonial Revival post office side-gable copper standing-seam roof full basement, dentil cornice, cast stone water table/sills/lintels, wood cupola centered above east main entrance, oversized 12/12 windows, 1962 L flat-roof addition west/north matching brick.

## Match decision

score115 point-in+name+address margin91; 1292m2 incl addition.
Chosen GERS `7a805ae9-f814-4236-af4d-0d8b368c381e` v2, score 115.0, dist 0.0 m,
area 1292 m², margin 90.7, sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.713972091674805, name 'Littleton Post Office', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Littleton Post Office'"].
Anchor = footprint ring vertex-mean (-105.01660466000001, 39.6129588), never the NRHP point [-105.01682051799997, 39.61300120800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.9×32.9 m block (u at -0.5°, front +v), gable_u roof, 1 story.
2. Openings/features: 7 front/back bays, 5 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 4.6 m / total 7.0 m — Overture 4.71m ~eave; total ridge 7.0, cupola above.
Gaps/inference: 1962 flat addition not separately massed. Mapillary not used.

## Judge reviews

# Independent judge — 100003671 Littleton Post Office (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2.5/2/3.5/3 = 2.70
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: centered wood cupola over east entrance token/absent, dentil cornice and oversized 12/12 windows not legible; gable spans addition too
footprintProblem: oversize-merged — 1962 flat-roof L addition under main gable extents
