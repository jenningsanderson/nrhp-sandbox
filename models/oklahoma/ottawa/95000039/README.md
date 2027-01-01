---
nrhp_ref: '95000039'
name: Cities Service Station
state: oklahoma
county: ottawa
city: Afton
address: Jct. of First St. and Central Ave.
gers_id: 4914eed0-5110-48d3-b0e9-7127d2eb0ade
overture_version: 1
status: finished
held_reason: null
lon: -94.960646
lat: 36.694829
eave_height_m: 4.1
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000039.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000039.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000039
sculpt: sculpt.py
anchor:
  lon: -94.960646
  lat: 36.694829
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009276a38f79bd57c08b620333f0584240d34b8c657abd57c08a422674f2584240cc6bdbe67cbd57c0c1eb8e20f05842408b96f2107cbd57c0c20b6cdfed5842409276a38f79bd57c08b620333f0584240
  bbox:
  - -94.960748
  - 36.694759
  - -94.960544
  - 36.694899
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 95000039 — Cities Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photo 1 viewed: Mission/Spanish Colonial Revival Cities Service Station, house-with-canopy type, rough stucco, flat roof with galvanized tin pent roofs imitating Spanish tile either side of canopy, widely overhanging eaves exposed stucco beams, stucco canopy open arches three sides on two thick piers over pump bay, storefront two center entrances flanked display windows under canopy, side fixed windows, square restroom extensions protruding both sides with low hipped pent roofs.

## Match decision

Chosen GERS `4914eed0-5110-48d3-b0e9-7127d2eb0ade` v1, score 90.0, dist 0.0 m,
area 140 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m'].
score 90.0 point-in-footprint, dist 0.0m, area 139.5m2, margin 66.3; footprint 15.9x8.9m station+canopy. Anchor = footprint ring vertex-mean (-94.960646, 36.694829), never the NRHP point
(-94.96066666799999, 36.69483181800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-7.9,7.9]
   v[-4.4,4.4], u at 29.9°,
   eave 4.1 m / total 5.3 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.84, 0.78, 0.68, 1] roof [0.55, 0.32, 0.24, 1] accent [0.4, 0.3, 0.24, 1],
   texture stucco.

Gaps/inference: awaiting independent judge; canopy arches simplified. Unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 95000039 Cities Service Station
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: canopy arches simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photo 1 viewed: Mission/Spanish Colonial Revival Cities Service Station, house-with-canopy type, rough stucco, flat roof with galvanized tin pent roofs imitating Spanish tile either side of canopy, widely overhanging eaves exposed stucco beams, stucco canopy open arches three sides on two thick piers over pump bay, storefront two center entrances flanked display windows under canopy, side fixed windows, s Model: 1. Massing: footprint-rooted rect u[-7.9,7.9] v[-4.4,4.4], u at 29.9°, eave 4.1 m / total 5.3 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not mo Match: score 90.0, dist 0.0 m, area 140 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m']. score 90.0 point-in-footprint, dist 0.0m, area 139.5m2, margin 66.3; footprint 15.9x8.9m station+canopy. Anchor = footprint ring vertex-mean (-94.960646, 36.694829), never the NRHP point (-94.96 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
