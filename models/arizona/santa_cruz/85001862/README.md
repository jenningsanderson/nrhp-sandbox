---
nrhp_ref: '85001862'
name: Mediterranean Style House
state: arizona
county: santa_cruz
city: Nogales
address: 124 Walnut
gers_id: b74fbd30-902d-46de-8245-4ff26ec2708c
overture_version: 1
status: finished
held_reason: null
lon: -110.94109817
lat: 31.33852987
eave_height_m: 3.6
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001862.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001862.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001862
sculpt: sculpt.py
anchor:
  lon: -110.94109817
  lat: 31.33852987
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009b72857739bc5bc001ab7e00ad563f403b4d0b033bbc5bc0a0f2f972b0563f40e75f819e3cbc5bc0f123230ca8563f406b5bde663bbc5bc08e7e8f55a5563f40004c63c53abc5bc06e5974a1a8563f40dc7580713abc5bc033b78ce5a7563f409b72857739bc5bc001ab7e00ad563f40
  bbox:
  - -110.9411999
  - 31.3384603
  - -110.9410075
  - 31.3386299
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 85001862 — Mediterranean Style House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge scores in JUDGE.md).

## Evidence
1917-30 1-story Mediterranean brick house 50x35ft, rusticated stucco, flat built-up roof, multiple arched/undulated parapet, Mission casements, trefoil arched main opening, recessed offset entry porch with compressed elliptical arch + Spanish clay tile, floral plaster relief; photo viewed. Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `b74fbd30-902d-46de-8245-4ff26ec2708c` v1, score 90.0, dist 0.0 m, area 166.2 m², margin 57.6, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-110.94109817, 31.33852987), never NRHP point [-110.94109157499997, 31.338567665000028]. Held/identity: awaiting judge.

## Model / stages / palette / heights
1. Massing: modelled block 15.5×10.5 m on footprint axes (u 56.6°, front +v, centre offset 0,0), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): Removed full-width red shed tile roof: flat built-up roof behind parapet, red tile only on entry-porch shed; undulated arched parapet blocks front/sides, trefoil lobes over main arch, floral relief discs. No other massing change.
Heights eave 3.6 m / total 4.4 m from form/photo proportion (inference where form silent). Palette wall [0.88, 0.82, 0.72, 1] roof [0.62, 0.32, 0.22, 1] accent [0.3, 0.25, 0.2, 1], texture stucco. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 85001862 (independent, az2-1 Santa Cruz)

Scores: 2/3/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: full-width red shed tile roof contradicts the documented flat built-up roof behind an arched/undulated parapet (tile belongs to the entry porch)
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: Footprint fit is excellent (166 m2 vs documented 50x35 ft) and arched openings, recessed porch with columns and parapet blocks are present. However the dominant sloped tile roof changes the silhouette from the photo, the trefoil main opening and floral relief are absent, and undulated parapet is reduced to three blocks.

Regression/detail check: No invented dormers/chimneys; porch arch is present but simplified; window rhythm is plausible, not over-regularised.

## Re-judge (stage-5, independent)

Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: undulated parapet reads as crenellated blocks and trefoil/floral relief are small tokens on the far facade
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Full-width red shed roof removed; flat built-up roof behind parapet with tile only on entry porch matches nomination/photo silhouette. Arched openings, recessed porch and rusticated stucco palette present; footprint 166 m2 fits documented 50x35 ft, point-in-footprint.

Regression/detail check: Vs stage-3: roof correction only plus documented parapet/trefoil/relief; no complexity without evidence, openings stay regular.
