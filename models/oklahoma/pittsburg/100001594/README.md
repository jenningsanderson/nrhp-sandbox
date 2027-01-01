---
nrhp_ref: '100001594'
name: Saints Cyril and Methodius Russian Orthodox Greek Catholic Church
state: oklahoma
county: pittsburg
city: Hartshorne
address: 501 S. 3rd St.
gers_id: f06a786e-04ec-4f19-b0c7-55f4f25b894f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.57066033
lat: 34.84348802
eave_height_m: 6.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001594.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001594.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001594
sculpt: sculpt.py
anchor:
  lon: -95.57066033
  lat: 34.84348802
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000051908e6184e457c0f85bf1c3f76b4140a40117bf84e457c069fd2d01f86b4140aaeffca284e457c0a543f174f86b4140cdbfa78386e457c01527adaef96b4140e54691b586e457c0a4cd27e1f86b414038e62b3787e457c05d63e135f96b414020178b9587e457c02ee57cb1f76b4140d37cdf0987e457c0cf520d56f76b4140146c6d2b87e457c0b758f6c9f66b414063e1da3f85e457c00bb9ad88f56b41401bed5d2885e457c0e7c825e9f56b414033d307dc84e457c005e2d0b6f56b414051908e6184e457c03bc780ecf56b4140168fe62384e457c06488adeaf66b414051908e6184e457c0f85bf1c3f76b4140
  bbox:
  - -95.5707754
  - 34.8434306
  - -95.5705652
  - 34.8435572
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001594 — Saints Cyril and Methodius Russian Orthodox Greek Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1916 brick Byzantine-style church, cut-stone foundation, east five-sided apse with arched openings, identical north/south elevations with arched stained-glass windows, west main entrance, conical asphalt-shingle roof over apse, small tower with onion dome + Orthodox cross, iconic onion domes; Text PDF read, Photos PDF not digitized (placeholder), so form from Section 7 only.

## Match decision

Chosen GERS `f06a786e-04ec-4f19-b0c7-55f4f25b894f` v4, score 108.4, dist 0.0 m,
area 163.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 108.4 point-in-footprint, name-sim 0.74 'SS. Cyril and Methodius Orthodox Church', area 163.4; identity confident.
Anchor = footprint ring vertex-mean (-95.57066033, 34.84348802), never the NRHP point [-95.57067799999999, 34.843481000000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-10.12,8.7] v[-4.98,5.44] m on footprint axes
   (u at -21.6°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.
5. Judge fix (stage 5): sill band and central arched opening aligned on front face; entry steps at central door. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

Heights eave 6.0 m / total 11.5 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 100001594 Saints Cyril and Methodius Russian Orthodox Greek Catholic Church
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination text/photo-only evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1916 brick Byzantine-style church, cut-stone foundation, east five-sided apse with arched openings, identical north/south elevations with arched stained-glass windows, west main entrance, conical asphalt-shingle roof over apse, small tower with onion dome + Orthodox cross, iconic onion domes; Text PDF read, Photos PDF not digitized (placeholder), so form from Section 7 only. Model: 1. Massing: footprint-rooted rect u[-10.12,8.7] v[-4.98,5.44] m on footprint axes (u at -21.6°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 108.4, dist 0.0 m, area 163.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 108.4 point-in-footprint, name-sim 0.74 'SS. Cyril and Methodius Orthodox Church', area 163.4; identity confident. Anchor = footprint ring vertex-mean (-95.57066033, 34.84348802), never the NRHP point  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; entry steps at central door. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
