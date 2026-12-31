---
nrhp_ref: '85001866'
name: Nogales High School
state: arizona
county: santa_cruz
city: Nogales
address: 209 Plum
gers_id: 94a162c2-93ad-4f1d-94d2-0b03995a2867
overture_version: 1
status: finished
held_reason: null
lon: -110.94113619
lat: 31.34021759
eave_height_m: 9.5
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001866.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001866.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001866
sculpt: sculpt.py
anchor:
  lon: -110.94113619
  lat: 31.34021759
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000008ac5145138bc5bc012c8db0022573f40be288b0c3cbc5bc0fda02e5228573f400bda3faa3cbc5bc05940571124573f407c7b7ce73cbc5bc0700c5c7924573f40dabffc5f3fbc5bc08b8ba37213573f409ebe54223fbc5bc09d3e4c0c13573f400384c5973fbc5bc027d2a2e30f573f40d0204fdc3bbc5bc03df94f9209573f4041800c1d3bbc5bc058e6adba0e573f4088a29b583bbc5bc01cb4571f0f573f409b1029bc3abc5bc0c6191e5613573f4095c61e903abc5bc073bf9e0a13573f40fabfd99c39bc5bc064f9049a19573f40c57b69e539bc5bc0463c7e141a573f408ff5793139bc5bc0915154ec1e573f40b901fad838bc5bc0141c03571e573f408ac5145138bc5bc012c8db0022573f40
  bbox:
  - -110.9413814
  - 31.3399898
  - -110.9409373
  - 31.340459
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001866 — Nogales High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1917 Nogales High School, 2.5 stories 150x70ft, Second Renaissance Revival brick/stucco, flat built-up roof, attic + ornamental metal cornice, steel awning windows, central portico triple door, tufa ashlar foundation, art-stone cartouches/brick tablets; photo long 2-story facade. Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `94a162c2-93ad-4f1d-94d2-0b03995a2867` v1, score 90.0, dist 0.0 m, area 1124.0 m², margin 74.5, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-110.94113619, 31.34021759), never NRHP point [-110.94114306899996, 31.340281997000034]. Held/identity: awaiting judge.

## Model / stages / palette / heights
1. Massing: modelled block 44×21 m on footprint axes (u 63.5°, front +v, centre offset 0,0), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
Heights eave 9.5 m / total 10.2 m from form/photo proportion (inference where form silent). Palette wall [0.78, 0.68, 0.58, 1] roof [0.45, 0.44, 0.45, 1] accent [0.3, 0.28, 0.26, 1], texture brick. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 85001866 (independent, az2-1 Santa Cruz)

Scores: 4/4/3/3/5 = 3.80
Verdict: PASS
Largest discrepancy: central portico, attic/cornice ornament and projecting end bays in the photo are simplified to flat bands and a shallow canopy
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: Long 44x21 m two-storey block on a point-in-footprint match, eleven front bays over two floors, central triple-door portico with columns/steps and cornice/string bands give the correct Second Renaissance Revival school reading. Cartouches/tablets and awning-window subdivision are not modelled; palette is plausible brick/stucco.

Regression/detail check: Window grid is regular as documented; no invented tower, dormers or signage.
