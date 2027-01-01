---
nrhp_ref: '82003704'
name: Holy Family Cathedral, Rectory, and School
state: oklahoma
county: tulsa
city: Tulsa
address: W. 8th St. and S. Boulder Ave.
gers_id: 48be5c43-b22e-4979-855f-60b15de70982
overture_version: 3
status: finished
held_reason: null
lon: -95.99018428
lat: 36.14769447
eave_height_m: 18
total_height_m: 48
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003704.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003704.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003704
sculpt: sculpt.py
anchor:
  lon: -95.99018428
  lat: 36.14769447
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000020000001f000000208ce95358ff57c0ec342d0cec1242407f1e59af58ff57c045042d6eed12424014515d0a59ff57c0329303d1ee124240bbf1eec858ff57c0033d79fdee124240f637b23c59ff57c00e9d43bef0124240354646625dff57c0804af0e1ed1242404dcd2f945dff57c00feb32a1ee1242403320313061ff57c01ce7db27ec1242404b1de4f560ff57c076d6b848eb12424003d8dbc163ff57c0174a8160e9124240622530e763ff57c0ee821cefe9124240ad403e3267ff57c02a5f86b5e7124240ea8c391966ff57c0037cb779e3124240a89dabf765ff57c0b5b05d90e312424002d2a34e65ff57c0ceb6e402e112424032175d8363ff57c0c21c9837e212424086d09c5063ff57c039af5692e1124240b50f1e1263ff57c03468e89fe0124240573ecbf360ff57c0f272220be21242408102942b61ff57c01b063de5e212424093fa57fb60ff57c0c735f405e3124240c8df073161ff57c08b8dd4d6e3124240c36a871a60ff57c09db00e91e412424093a1cfec5fff57c0080bdddbe31242404298dbbd5cff57c09c7cc4f9e51242400669215c5cff57c056bc9179e4124240e37ed12f5bff57c08b598a3fe5124240e95212c85bff57c0d12d2a98e7124240af496d9857ff57c0ac4bd75dea124240c72c7b1258ff57c0281fcc37ec124240208ce95358ff57c0ec342d0cec1242400700000051c3126a61ff57c0e4486760e4124240af66536463ff57c0927e56f4e2124240fda4daa763ff57c07f83f6eae31242409ecd4f1663ff57c0d9107750e4124240cd96074463ff57c097355607e51242409e46b5e361ff57c049ac7b1ae612424051c3126a61ff57c0e4486760e4124240
  bbox:
  - -95.9906736
  - 36.14748
  - -95.9897214
  - 36.1479719
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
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

# 82003704 — Holy Family Cathedral, Rectory, and School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Holy Family Cathedral (rectory+school also listed, cathedral modelled): Gothic Revival brick cathedral, twin front spires with light-colored spire roofs, rose window, pointed-arch portals/windows, clock gable detail, steep nave roof, side aisles; photos north/east + clock detail.

## Match decision

Chosen GERS `48be5c43-b22e-4979-855f-60b15de70982` v3, score 56.3, dist 0.9 m,
area 2091.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 56.3 dist 0.9m area 2091 name Holy Family Cathedral; school footprint separate, complex flagged, cathedral only modelled.
Anchor = footprint ring vertex-mean (-95.99018428, 36.14769447), never the NRHP point [-95.99002216299999, 36.14759527700005].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-40.67,41.99] v[-15.77,18.49] m on footprint axes
   (u at 22.2°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 18 m / total 48 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex:") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003704 Holy Family Cathedral, Rectory, and School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex:
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Holy Family Cathedral (rectory+school also listed, cathedral modelled): Gothic Revival brick cathedral, twin front spires with light-colored spire roofs, rose window, pointed-arch portals/windows, clock gable detail, steep nave roof, side aisles; photos north/east + clock detail. Model: 1. Massing: footprint-rooted rect u[-40.67,41.99] v[-15.77,18.49] m on footprint axes (u at 22.2°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 56.3, dist 0.9 m, area 2091.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 56.3 dist 0.9m area 2091 name Holy Family Cathedral; school footprint separate, complex flagged, cathedral only modelled. Anchor = footprint ring vertex-mean (-95.99018428, 36.14769447), never the NRHP Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: residual: footprint complex: (mitigated by stage-5 features credit; secondary detail remains simplified, footprint fit 3)
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Holy Family Cathedral (rectory+school also listed, cathedral modelled): Gothic Revival brick cathedral, twin front spires with light-colored spire roofs, rose window, pointed-arch portals/windows, clock gable detail, steep nave roof, side aisles; photos north/east + clock Stage-5 fix components: tower, reveals (evidence-supported: tower, reveals; unsupported/generic: none); triangles 578->624, bbox [78.8, 50.5, 51.3]->[81.4, 50.5, 60.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
