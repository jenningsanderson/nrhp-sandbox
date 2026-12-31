---
nrhp_ref: '85001863'
name: Mediterranean Style House
state: arizona
county: santa_cruz
city: Nogales
address: 116 Walnut
gers_id: 827b0616-5425-45f8-b2e9-163ce2a52c5c
overture_version: 1
status: finished
held_reason: null
lon: -110.9407948
lat: 31.33838026
eave_height_m: 3.7
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001863.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001863.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001863
sculpt: sculpt.py
anchor:
  lon: -110.9407948
  lat: 31.33838026
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000056bec2dd34bc5bc000cadfbda3563f40205d11a136bc5bc034338eeca5563f40968d734037bc5bc00723f609a0563f406163a8d436bc5bc02be56b859f563f403d00f3da36bc5bc062fe65529e563f40732d5a8036bc5bc06e08443e9e563f40b5d7cc6b36bc5bc07321a00c9f563f403ea76acc35bc5bc062fe65529e563f40f6c9f6c635bc5bc0f09ea8119f563f4026512ff834bc5bc04a3261ea9d563f4009ae4dbe34bc5bc0b4c876be9f563f40623bce2335bc5bc03112352ca1563f4056bec2dd34bc5bc000cadfbda3563f40
  bbox:
  - -110.9408723
  - 31.3383471
  - -110.9407192
  - 31.3384693
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001863 — Mediterranean Style House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge scores in JUDGE.md).

## Evidence
1917-30 1-story Mediterranean brick house 40x30ft, stucco, flat/shed Spanish clay tile roof, round-arched single/grouped French windows, corner recessed entry, crenelated circular entrance portico, wrought-iron grilles; photo: round portico left, 4 tall arched windows. Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `827b0616-5425-45f8-b2e9-163ce2a52c5c` v1, score 37.3, dist 2.7 m, area 127.2 m², margin 7.6, sources ['OpenStreetMap'], evidence ['dist 2.7m']. Anchor = footprint ring vertex-mean (-110.94079480, 31.33838026), never NRHP point [-110.94077626499995, 31.33847729300004]. Held/identity: awaiting judge; identity score 37.3 dist2.7m margin 7.6 over neighbour.

## Model / stages / palette / heights
1. Massing: modelled block 12.5×10.0 m on footprint axes (u 160.2°, front +v, centre offset 0,0), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): Solid portico cylinder replaced with open ring of piers, 4 tall arched openings with iron grilles framing entry, entablature disc and refined merlons; tile shed inset behind parapet and lowered. Front 4 arched windows unchanged.
Heights eave 3.7 m / total 4.6 m from form/photo proportion (inference where form silent). Palette wall [0.9, 0.85, 0.76, 1] roof [0.6, 0.3, 0.2, 1] accent [0.28, 0.24, 0.2, 1], texture stucco. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 85001863 (independent, az2-1 Santa Cruz)

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: circular entrance portico is a solid oversized cylinder with no arched openings, blocking the corner entry it should frame
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: Four tall arched front windows, stucco palette and crenellated circular portico capture the photo's identity. The portico lacks its arched openings/grilles, the red shed roof is more prominent than the flat/shed tile behind parapet in the photo, and identity margin is modest (score 37.3, 2.7 m).

Regression/detail check: Crenellations are chunky blocks rather than refined merlons; no spurious tower/spire added.

## Re-judge (stage-5, independent)

Final scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: inset red tile shed roof is still more prominent than in the photo and portico piers render dark/muddled
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Open circular portico with piers, four arched openings/grilles and merlons now frames the corner entry instead of a solid cylinder; four tall arched front windows and stucco/tile palette match photo. Identity margin modest (score 37.3) but area fits 40x30 ft.

Regression/detail check: Vs stage-3: portico opened and roof inset/lowered, front windows unchanged; no invented signage/chimney, arches regular.
