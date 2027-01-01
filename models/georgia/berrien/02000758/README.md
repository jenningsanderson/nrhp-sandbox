---
nrhp_ref: 02000758
name: Alapaha Colored School
state: georgia
county: berrien
city: Alapaha
address: Henry St., S of jct. with George St.
gers_id: 381a9422-8cb7-4712-ac33-9e2a4e5d5245
overture_version: 4
status: finished
held_reason: null
lon: -83.22381742
lat: 31.37849012
eave_height_m: 6.8
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000758.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000758.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000758
sculpt: sculpt.py
anchor:
  lon: -83.22381742
  lat: 31.37849012
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b715b13e54ce54c095997741e9603f4064cf9ecb54ce54c0f1587dbfe2603f40e8b92af551ce54c046bf6cf1df603f4059a31ea251ce54c02c5789c3e3603f401d8535df52ce54c073bb97fbe4603f403582e8a452ce54c05ae322ade7603f40b715b13e54ce54c095997741e9603f40
  bbox:
  - -83.2239255
  - 31.3784171
  - -83.2237325
  - 31.3785592
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000758 — Alapaha Colored School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 3.5/3.5/3.5/3.5/3.5 = 3.5 PASS (JUDGE.md, footprintProblem: none); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1924 two-story frame school (Photos 1, 2, 4 viewed): low-pitched hipped metal roof, interior chimney, exposed rafter tails, novelty-board siding (weathered in photos), front shed porch with pressed-metal roof, single/paired double-hung windows, central double doors, brick piers; 1945 one-story rear ell with metal gable roof and triple windows, attached at the south classroom.

## Match decision

Chosen GERS 381a9422-8cb7-4712-ac33-9e2a4e5d5245 v4, score 38.7, dist 1.3 m, area 160.6 m², Microsoft ML Buildings, margin 13.7. Exact-name OSM candidate d19a8186-01f8-4880-920e-cb9ab3c36028 (score 25.0, 57.9 m south) explicitly rejected: nomination UTM and NRHP point converge on the chosen footprint, and its rotated main block + southern rear ell matches the documented plan, while the named footprint's proportions do not. Identity confidence moderate-high; duplicate-name footprint flagged for coordinator.
Anchor = footprint ring vertex-mean (-83.22381742, 31.37849012), never the NRHP point
(-83.22376245699996, 31.378407551000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.46×17.14 m frame (u at -106.2°), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, vents/signs as documented; lettering not modelled.
5. Fix (judge largest, despite PASS): main hip lowered 8.7→7.9 m ridge (low-pitched metal hip, Photos 1-2), interior chimney now dark-brick accent (was wall-coloured; accent recoloured dark brick, also piers).

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: Porch projects beyond ML footprint (small shed porch not captured); siding colour is weathered novelty board as photographed, original paint unknown; unseen window counts follow documented single/paired rhythm.
Mapillary not used — NPS text/photos were sufficient (Baker courthouse: NPS photos
not digitized, front checked against cached Wikimedia Commons photo).

## Judge reviews

Judge: j-ga8a (separate agent 4d8c10e9-246d-4a11-9f6c-244977e9944b, not sculptor). Evidence: nomination Section 7 text + cached Photos/montage in cache-ga8a (80004443: NPS photos not digitized, cached Wikimedia front photo) vs candidate.gltf render (pipeline/render_gltf_png.py) and sculpt.py palette/features. Pass bar mean>=3.5, none<3, footprint>=3. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: main hipped roof reads steeper/more pyramidal than the low-pitched metal hip in Photos 1-2, and the interior chimney is wall-coloured rather than brick.
footprintProblem: none

Critique: Two-story main block plus one-story rear ell with gable roof and triple windows matches Photos 2-4; central double doors, front shed porch with posts/deck/steps, single/paired double-hung windows, exposed-rafter brackets and brick piers are present and regular. Weathered novelty-board brown-grey siding and grey metal roofs match the photographed condition (original paint unknown, honestly flagged). Porch projects beyond the ML footprint as documented. Chosen footprint score 38.7/dist 1.3m with main+ell shape converging; rejected exact-name candidate 57.9m south is documented, duplicate-name flag remains for coordinator but does not defeat this footprint.
Regression/detail check: window regularity and paired rhythm preserved, no invented dormers/signage; chimney present (colour only), porch silhouette correct. No regression.

Final re-judge (stage-5): rj-ga8a (separate agent 41118e78-4e9e-4b76-a476-790d8516de42, not sculptor, not stage-3 judge). Evidence: nomination Section 7 text + Photos PDF viewed (cache-ga8a not found on disk; NPS Text/Photos PDFs re-fetched sequentially cache-first to /tmp/rj-ga8a/cache; 80004443 NPS photos not digitized, text-only, front per README's cached-Wikimedia description not re-viewed) vs candidate.gltf (=rounds/stage-5.gltf, byte-identical) render via pipeline/render_gltf_png.py, stage-3 render for regression, and sculpt.py palette/features. Pass bar mean>=3.5, none<3, footprint>=3. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3.5/3.5/4/3.5 = 3.6
Verdict: PASS
Largest discrepancy: front shed porch and single/paired window rhythm remain simplified versus Photos 1-2, and siding colour is the weathered photographed condition (original paint unknown, honestly flagged).
footprintProblem: none

Critique: Stage-5 fix lands: main hip lowered to low-pitched metal hip (Photos 1-2), interior chimney and piers now dark brick. Two-story main block plus one-story rear gable ell with triple windows, central double doors, porch posts/deck/steps, exposed-rafter brackets match Photos 2-5. Weathered novelty-board siding/grey metal roofs correct as photographed. Chosen footprint score 38.7/dist 1.3m, main+ell shape converges; rejected exact-name candidate 57.9m south documented.
Regression/detail check: window regularity/paired rhythm preserved stage-3->5, no invented dormers/signage, chimney colour fixed, porch silhouette correct. No regression.
