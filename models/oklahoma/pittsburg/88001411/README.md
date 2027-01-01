---
nrhp_ref: '88001411'
name: Cole Chapel School
state: oklahoma
county: pittsburg
city: Hartshorne
address: N of Hartshorne
gers_id: 223e0321-6fe6-424f-8bfa-1b1f74e7270b
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 34.4 dist 5.6m area 94.1 vs nomination
  122.6m2, margin 34.4; identity_held (size smaller). Awaiting independent judge.'
lon: -95.5424556
lat: 34.90563323
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001411.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001411.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001411
sculpt: sculpt.py
anchor:
  lon: -95.5424556
  lat: 34.90563323
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000025a1e359b8e257c0c2813573ed73414013640454b8e257c094ade419ea734140f6227fd5b6e257c03baa9a20ea73414008605edbb6e257c0fe3dc27aed73414025a1e359b8e257c0c2813573ed734140
  bbox:
  - -95.5425019
  - 34.9055817
  - -95.5424093
  - 34.9056848
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; identity_held: score 34.4 dist 5.6m area 94.1 vs nomination
    122.6m2, margin 34.4; identity_held (size smaller). Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001411 — Cole Chapel School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Cole Chapel School: WPA one-room, single-story rectangular 55x24ft cut/roughly coursed native sandstone, gabled roof, west front wood sash windows on cut stone sills reaching to eaves, arched front doorway covered by small porch; photo NE view.

## Match decision

Chosen GERS `223e0321-6fe6-424f-8bfa-1b1f74e7270b` v4, score 34.4, dist 5.6 m,
area 94.1 m², sources ['Microsoft ML Buildings']. score 34.4 dist 5.6m area 94.1 vs nomination 122.6m2, margin 34.4; identity_held (size smaller).
Anchor = footprint ring vertex-mean (-95.54245560, 34.90563323), never the NRHP point [-95.54236743699994, 34.905545510000024].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-5.65,5.65] v[-4.16,4.16] m on footprint axes
   (u at -89.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; sill band and central arched opening aligned on front face; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("identity/footprint held: score 34.4 dist 5.6m area 94.1 vs nomination 122.6m2, margin 34.4; identity_held (size smaller). Awaiting independent judge.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 3.8 m / total 6.0 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 88001411 Cole Chapel School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: score 34.4 dist 5.6m area 94.1 vs nomination 122.6m2, margin 34.4; identity_held (size smaller). Awaiting independent judge.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Cole Chapel School: WPA one-room, single-story rectangular 55x24ft cut/roughly coursed native sandstone, gabled roof, west front wood sash windows on cut stone sills reaching to eaves, arched front doorway covered by small porch; photo NE view. Model: 1. Massing: footprint-rooted rect u[-5.65,5.65] v[-4.16,4.16] m on footprint axes (u at -89.4°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 34.4, dist 5.6 m, area 94.1 m², sources ['Microsoft ML Buildings']. score 34.4 dist 5.6m area 94.1 vs nomination 122.6m2, margin 34.4; identity_held (size smaller). Anchor = footprint ring vertex-mean (-95.54245560, 34.90563323), never the NRHP point [-95.54236743699994, 34.905545510000024]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: score 34.4 dist 5.6m area 94.1 vs nomination 122.6m2, margin 34.4; identity_held (size smaller). Awaiting independent judge.
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; sill band and central arched opening aligned on front face; entry transom light and continuous sill band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
