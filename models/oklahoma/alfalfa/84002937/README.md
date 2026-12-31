---
nrhp_ref: '84002937'
name: Alfalfa County Courthouse
state: oklahoma
county: alfalfa
city: Cherokee
address: Grand Ave.
gers_id: f53e265f-e27f-4c60-a02b-74382d55cc6f
overture_version: 4
status: finished
held_reason: null
lon: -98.35666985
lat: 36.75521815
eave_height_m: 12.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002937.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002937.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002937
sculpt: sculpt.py
anchor:
  lon: -98.35666985
  lat: 36.75521815
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000a6af816d69658c0811255aea6604240d6adf94cd19658c05d9896a2a660424006329644d19658c0fa85b24baf60424039ee940ed69658c01d007157af6042400a6af816d69658c0811255aea6604240
  bbox:
  - -98.356817
  - 36.7550853
  - -98.3565227
  - 36.755351
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002937 — Alfalfa County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1921 three-story rectangular faced-gypsum-block courthouse, rusticated ground floor, four Tuscan columns front second-to-third story over recessed space, pilasters other sides alternating paired 1/1 windows, centered doorways each side triangular pediments console brackets, projecting cornice low parapet. Photo 1 viewed.

## Match decision

Chosen GERS `f53e265f-e27f-4c60-a02b-74382d55cc6f` v4, score 90.0, dist 0.0 m,
area 761.7 m², sources Microsoft ML Buildings. score90 point-in-footprint 762m2 26x29m; confident.
Anchor = footprint ring vertex-mean (-98.35666985, 36.75521815), never the NRHP point
(-98.35652549499997, 36.75516569100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 12.2 m / total 13.4 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Judge reviews

# Judge — 84002937 Alfalfa County Courthouse
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 4/3.5/3.5/3.5/4.5 = 3.80
Verdict: PASS
Largest discrepancy: front Tuscan columns/recessed space and pedimented doorways read thin vs photo; lettering/ornament simplified.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story gypsum block, rusticated ground floor, pilasters, paired 1/1 windows and parapet fit footprint/photo. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: flat parapet silhouette correct; no spurious dormers/chimneys; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.
