---
nrhp_ref: 83004041
name: Learned, Amos, Farm
state: new-hampshire
county: cheshire
city: Dublin
address: NH 137
gers_id: 32a43bd5-e161-49a4-8783-757d285cfa3c
overture_version: 4
status: finished
lon: -72.024026317
lat: 42.8930533
eave_height_m: 2.9
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004041.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004041.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004041
sculpt: sculpt.py
anchor:
  lon: -72.024026317
  lat: 42.8930533
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000665bbc0e8b0152c060dff3684f72454077989b148b0152c07f1244824e724540f6dcf8c9870152c019a9f7544e72454020459db9870152c071e888d75072454042b687188a0152c01e1840f8507245403cb198228a0152c0a8a55e5c4f724540665bbc0e8b0152c060dff3684f724540
  bbox:
  - -72.0241138
  - 42.8930155
  - -72.023909
  - 42.893096
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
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

# 83004041 — Learned, Amos, Farm

Bespoke sculpt.py, no arguments, writes candidate.gltf. Rounds stage-1/2/3 in rounds/. Status held, awaiting independent judge; no scores claimed. Mapillary not used — NPS text+photos sufficient.

## Evidence (Section 7/18 read; Photos PDF viewed)
c.1808 classic Cape, 1.5 storeys, low roofline, gable end facing road (east, NH 137), wood clapboard, irregular 6/6 fenestration, small central chimney, small west addition same style, glassed porch south, double 6/6 east. Photo (back+side): light clapboard, steep gable, double windows on gable end.

## Match decision
Assumptive, identity_held: nearest GERS score 32.9, dist 7.1 m, area 112.5 m2, 16.7x8.9 m E-W plan fits Cape + west leg with gable east to Rt 137. REJECTED 8024d5ee-083c-4499-8ab6-14e855bdd8ca (35.9 m, 57.5 m2) outbuilding/garage scale. Anchor = footprint ring vertex-mean (-72.024026317, 42.893053300), never NRHP point [-72.02382800199996, 42.89299743300006].

## Model / stages / heights
1 massing: main Cape ridge E-W + lower west addition. 2 openings: irregular 6/6, double gable-end windows both levels, door. 3 refinement: glassed south porch glazing, small central chimney, trim/base bands, steps. Light clapboard palette. Heights eave 2.9 m / total 5.6 m from storey count + photo proportion. Unseen elevations follow documented rhythm (inference).

## Judge reviews

# Judge review — 83004041 Learned, Amos, Farm
Judge agent: separate judge 7fc15b46-73a7-4bbb-91cb-98a226a1574b
Scores: M/O/F/Mat/FP = 4/4/4/4/3 = 3.80
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Loosen the regularised fenestration to the documented irregular 6/6 pattern and verify the west addition/glass porch extents.
footprintProblem: unsure-match
Inventory/photo: c.1808 classic 1.5-storey Cape, low roofline, gable end east to road, clapboard, irregular 6/6, small central chimney, small west addition, glassed south porch, double 6/6 east. Model reproduces Cape massing, east gable, lower west leg, glass porch band, chimney and double gable windows. Openings are more regular than documented and porch/addition proportions are inferred. Light clapboard/dark roof matches. Assumptive 7.1m match but plan/gable orientation converge, footprint 3.
Regression/detail pass: window regularity and silhouette details (chimneys, dormers, tower/pergola/gambrel/Mansard as applicable) checked against NPS text/photos; identity scrutiny applied to assumptive matches flagged in README.
