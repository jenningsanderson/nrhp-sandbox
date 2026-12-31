---
nrhp_ref: '72000524'
name: Rush County Courthouse
state: kansas
county: rush
city: La Crosse
address: 715 Elm St.
gers_id: 01ec16d0-d414-4531-b9ba-48521a6195c1
overture_version: 2
status: finished
held_reason: null
lon: -99.31138478571428
lat: 38.53023674999999
eave_height_m: 8.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000524.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000524.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000524
sculpt: sculpt.py
anchor:
  lon: -99.31138478571428
  lat: 38.53023674999999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000af0d709cefd358c028165344e14343400eb44cd0f0d358c028165344e14343404354e1cff0d358c02ab8697ddb43434068bdce3cefd358c02ab8697ddb43434068bdce3cefd358c06c031ce7db434340ed061be8ebd358c001c3f2e7db434340ed061be8ebd358c0befb3e77dd4343407c65deaaebd358c0befb3e77dd4343407c65deaaebd358c06420cf2edf434340169dd1fbebd358c06420cf2edf434340e1fc3cfcebd358c04bbe2374e1434340ceead3e0ecd358c04bbe2374e1434340ceead3e0ecd358c0164f3dd2e0434340af0d709cefd358c0164f3dd2e0434340af0d709cefd358c028165344e1434340
  bbox:
  - -99.3115731
  - 38.5301358
  - -99.311259
  - 38.5303178
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 72000524 — Rush County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed)

1888-era two-story reddish-brown face-brick courthouse, full basement, 4-ft rough limestone water table, generally rectangular plan; SE semicircular tower to roof line with steep cone roof + ornamental spire; NE square tower above roof line, now flat-topped (steep hip removed), arched openings + recessed circular decorations at top; projecting central-east entrance above roof line ending in gable, stone stairs, semicircular ornamental stone arch; hip roof with two ridge heights, shingle covered; wide multi-pane semicircular-arched windows on entrance wall + NE tower second floor, other windows rectangular with stone sills/lintels integrated in stone belt line. Photos: east facade + north side viewed. Mapillary not used — NPS text/photos were sufficient. Where the Photos PDF returned a placeholder PNG, photos embedded in the Text PDF were rendered and viewed.

## Match decision

Chosen GERS `01ec16d0-d414-4531-b9ba-48521a6195c1` v2, score 58.8, dist 6.2 m, area 471.3 m², sources OpenStreetMap, Microsoft ML Buildings. Chosen score 58.8, dist 6.2 m, area 471.3 m2, name-sim 1.00 'Rush County Courthouse', margin 55.0 over 161.4 m2 neighbour. Identity confident.
Anchor = footprint ring vertex-mean (-99.31138478571428, 38.53023674999999), never the NRHP point (-99.31129072899995, 38.53009290000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/awnings as documented; lettering not modelled.

Main hip-roofed brick block + projecting gabled east entrance + flat-topped NE square tower + SE round tower with cone/spire. Eave 8.5 m (basement+2 stories, Overture height 8.90 m), total 11.5 m cone (entrance gable 12.0). Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 72000524 Rush County Courthouse

Independent judge (not sculptor). Evidence: nomination Section 7 + photos from sculptor cache (cache-ks2-3 / cache-ks2-9), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette check. Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: hip roof reads as a single shallow plane rather than two ridge heights, and NE tower flat top is a thin slab barely above roofline
footprintProblem: none

Critique: Reddish-brown brick block, projecting gabled east entrance with arched openings/steps, SE semicircular tower with cone + spire finial (spire, not statue), flat-topped NE square tower with arched openings and circular decoration, limestone water table/belt line all match text and east/north photos. Windows regular on all elevations. Footprint named match, area/dims coherent. Minor: cone could be steeper, basement windows sparse.

Regression/detail check: window regularity and bay rhythm checked against photos; silhouette details (chimneys, dormers, porch/tower/hoods, signage/lettering not modelled) checked — see critique. No complexity added without evidence noted beyond items flagged above.
