---
nrhp_ref: '84003145'
name: Mulhall United Methodist Church
state: oklahoma
county: logan
city: Mulhall
address: Bryant and Craig Sts.
gers_id: ab247f31-d5e3-4313-83ba-e9159724bc11
overture_version: 1
status: finished
held_reason: null
lon: -97.404048
lat: 36.063518
eave_height_m: 5.2
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003145
sculpt: sculpt.py
anchor:
  lon: -97.404048
  lat: 36.063518
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008328a95ddd5958c0c61c5fd61f08424055f59782da5958c0e4631cc81f08424043b8b87cda5958c03c5bf6da2208424071ebc957dd5958c0b3d30fea220842408328a95ddd5958c0c61c5fd61f084240
  bbox:
  - -97.404136
  - 36.06347
  - -97.40396
  - 36.063566
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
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

# 84003145 — Mulhall United Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photos: 1.5-story 38x51ft church, coursed ashlar native red sandstone lower + white fish-scale wood shingles gables, gable roof cross gable SW corner, west facade four pointed-arch 1/1 windows, round wagon-wheel window gable ends, north four pointed-arch, NW bell tower square base tent roof weathervane scroll brackets triangular pediments over louvered openings, rear three-sided bay. 1961 Sunday-school addition NE not modelled. Photos viewed.

## Match decision

Chosen GERS `ab247f31-d5e3-4313-83ba-e9159724bc11` v1, score 38.1, dist 1.9 m,
area 163 m², sources OpenStreetMap, evidence ['dist 1.9m'].
score 38.1 dist 1.9m; extents match 38x51ft; larger NE candidate is 1961 addition. Anchor = footprint ring vertex-mean (-97.404048, 36.063518), never the NRHP point
(-97.40401588899994, 36.063452838000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.7×10.4 m block at frame centre (-0.0, -0.0), u at -1°,
   front W, roof cross, eave 5.2 m / total 11.5 m.
2. Openings: 4 front bays, 4 side bays, floors [0], window (0.9, 2.2) m
   kind gothic, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.58, 0.36, 0.28, 1] roof [0.25, 0.24, 0.23, 1] accent [0.92, 0.9, 0.84, 1],
   texture stone.

Gaps/inference: shingle gable colour via accent only; addition excluded flagged complex. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex: shingle gable colour via accent only") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003145 Mulhall United Methodist Church
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex: shingle gable colour via accent only
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photos: 1.5-story 38x51ft church, coursed ashlar native red sandstone lower + white fish-scale wood shingles gables, gable roof cross gable SW corner, west facade four pointed-arch 1/1 windows, round wagon-wheel window gable ends, north four pointed-arch, NW bell tower square base tent roof weathervane scroll brackets triangular pediments over louvered openings, rear three-sided bay. 1961 Sunday-school addition Model: 1. Massing: footprint-rooted 15.7×10.4 m block at frame centre (-0.0, -0.0), u at -1°, front W, roof cross, eave 5.2 m / total 11.5 m. 2. Openings: 4 front bays, 4 side bays, floors [0], window (0.9, 2.2) m kind gothic, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in  Match: score 38.1, dist 1.9 m, area 163 m², sources OpenStreetMap, evidence ['dist 1.9m']. score 38.1 dist 1.9m; extents match 38x51ft; larger NE candidate is 1961 addition. Anchor = footprint ring vertex-mean (-97.404048, 36.063518), never the NRHP point (-97.40401588899994, 36.063452838000046). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/3 = 3.60
Verdict: PASS
Largest discrepancy: footprint complex: shingle gable colour via accent only
footprintProblem: complex
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
