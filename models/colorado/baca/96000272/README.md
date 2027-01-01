---
nrhp_ref: 96000272
name: Stonington First Methodist--Episcopal Church
state: colorado
county: baca
city: Stonington
address: 48854 Co. Rd. X
gers_id: 597ac87d-b227-4845-b548-ae55d4e1d022
overture_version: 2
status: finished
held_reason: null
lon: -102.1886444
lat: 37.294423625
eave_height_m: 4.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000272
sculpt: sculpt.py
anchor:
  lon: -102.1886444
  lat: 37.294423625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c6a354c2138c59c05826570cb2a542400249d8b7138c59c05a0aed41ada54240a4a597bd118c59c0e9c4d44cada54240680014c8118c59c052216816b2a54240c6a354c2138c59c05826570cb2a54240
  bbox:
  - -102.188706
  - 37.2943499
  - -102.1885828
  - 37.2944973
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000272 — Stonington First Methodist--Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF in cache (sheet pending view, text detailed))

Gothic Revival frame church, clapboard, concrete-block foundation, steeply pitched front-gable wood-shingle roof, decorative diamond/square shingles on gables and tower. Offset entrance with gabled porch on metal poles, double doors with transoms, two pointed-arch windows beside entrance, small segmental-arch gable window. Four evenly spaced pointed-arch windows each east/west elevation. Square bell tower at northeast roof corner, louvered openings, pyramidal roof, weathervane. Rear beveled bay with two pointed-arch windows.

## Match decision

Named candidate score 53.2 at 8.1 m; footprint 16.2×10.7 m vs nomination 52×32 ft (15.8×9.8 m).
Chosen GERS `597ac87d-b227-4845-b548-ae55d4e1d022` v2, score 53.2, dist 8.1 m,
area 174 m², sources OpenStreetMap, Microsoft ML Buildings, Overture height 3.6564109325408936.
Anchor = footprint ring vertex-mean (-102.1886444, 37.294423625), never the NRHP point [-102.18851721099998, 37.29454651800006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.2×10.7 m block (u at -89.2°, front W), steep front-gable nave + NE bell tower.
2. Openings/features: pointed-arch side windows x4, offset double door.
3. Refinement: entrance porch, rear bay, tower pyramid.

Heights eave 4.4 m / total 8.6 m — Eave 4.4m/total 8.6m ridge (tower 10.5m in model features) photo/text proportion; Overture 3.66m low.
Gaps/inference: Decorative shingle pattern represented by accent band only. Mapillary not used.

## Judge reviews

# Independent judge — baca/96000272

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Decorative diamond/square shingles and weathervane omitted; porch poles/rear bay coarse.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
