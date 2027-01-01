---
nrhp_ref: 93000200
name: IOOF Hall
state: colorado
county: mesa
city: De Beque
address: Jct. of 4th St. and Curtis Ave.
gers_id: e5f55984-f5c9-4a4a-8af7-e972ac30bfe1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.21466355000001
lat: 39.3334819
eave_height_m: 6.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000200
sculpt: sculpt.py
anchor:
  lon: -108.21466355000001
  lat: 39.3334819
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009EA4AFD6BF0D5BC0179925A6B0AA43409EA4AFD6BF0D5BC0597A7E62AEAA4340B9CDAF41BA0D5BC0C5BAA761AEAA4340B9CDAF41BA0D5BC076CF70B9B0AA43409EA4AFD6BF0D5BC0179925A6B0AA4340
  bbox:
  - -108.2148339
  - 39.3334467
  - -108.2144932
  - 39.3335182
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000200 — IOOF Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: IOOF two-story frame 25x93ft concrete foundation stamped metal siding resembling stone block, rolled asphalt roof slants rear, three-bay storefront recessed double doors transom band secondary cornice upper windows parapet.

## Match decision

score90 point-in margin62; 230m2 vs 25x93ft 216m2 excellent.
Chosen GERS `e5f55984-f5c9-4a4a-8af7-e972ac30bfe1` v2, score 90.0, dist 0.0 m,
area 230 m², margin 61.8, sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.236880779266357, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-108.21466355000001, 39.3334819), never the NRHP point [-108.21467236299998, 39.33348067800006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.4×7.9 m block (u at 0.5°, front +v), shed roof, 2 stories.
2. Openings/features: 3 front/back bays, 6 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.2 m / total 7.4 m — Overture 5.24m mid; two-story form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 93000200 IOOF Hall (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/2.5/3.5/4.5 = 3.40
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: long shed-roof hall and three-bay storefront end read; parapet/secondary cornice weak and roof has notch artifact
footprintProblem: none
