---
nrhp_ref: 100010081
name: Knights of Pythias (KP) Building
state: colorado
county: montrose
city: Montrose
address: 33 South Cascade Avenue
gers_id: 3632c35e-e7d0-41b0-87a3-42e773d3e4e2
overture_version: 5
status: held
held_reason: below judge pass bar (mean 1.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.8760872625
lat: 38.4794572125
eave_height_m: 7.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010081
sculpt: sculpt.py
anchor:
  lon: -107.8760872625
  lat: 38.4794572125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000049B31E6313F85AC0610B8B9B643D4340E2ADF36F17F85AC08E5A61FA5E3D434061657E7F14F85AC0CC423BA7593D434067599CD612F85AC0154328A5563D434058CFA4A80EF85AC0DDE9735A5C3D4340938895760FF85AC094EFBECF5D3D4340EDABBC2E0DF85AC05122D3EB603D4340989E550B11F85AC0B32B88DC673D434049B31E6313F85AC0610B8B9B643D4340
  bbox:
  - -107.8764305
  - 38.4792067
  - -107.8758046
  - 38.4797321
publishable: false
footprint_problem: oversize-merged
quality:
  verdict: HELD
  score: 1.5
  scores_massing_openings_features_materials_footprint:
  - 1.5
  - 1.5
  - 1.0
  - 1.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 1.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010081 — Knights of Pythias (KP) Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (none digitized (both PDFs placeholder))

NO digitized evidence: both PDFs placeholder. Inferred only footprint 1606m2 merged City Hall block height 6.99m, South Cascade lodge — two-story flat brick commercial assumed NOT documented.

## Match decision

score34 dist6m but footprint named City Hall merged block shared with city hall record; flagged merged.
Chosen GERS `3632c35e-e7d0-41b0-87a3-42e773d3e4e2` v5, score 33.9, dist 6.1 m,
area 1606 m², margin 12.7, sources OpenStreetMap, Microsoft ML Buildings, Overture height 6.991725921630859, name 'City Hall', evidence ['dist 6.1m'].
Anchor = footprint ring vertex-mean (-107.8760872625, 38.4794572125), never the NRHP point [-107.87628199999995, 38.479242000000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.6×45.5 m block (u at -48.7°, front +v), flat roof, 2 stories.
2. Openings/features: 6 front/back bays, 6 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.4 m / total 8.2 m — Overture 6.99m ~eave.
Gaps/inference: ALL form inferred placeholder-grade. Mapillary not used.

## Judge reviews

# Independent judge — 100010081 Knights of Pythias (KP) Building (montrose County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (not-digitized — Text and Photos PDFs both placeholder); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 1.5/1.5/1/1.5/2 = 1.50
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: no digitized evidence and merged footprint: two-story flat brick block is inferred placeholder, not documented lodge form
footprintProblem: oversize-merged — merged City Hall block, form unverified
