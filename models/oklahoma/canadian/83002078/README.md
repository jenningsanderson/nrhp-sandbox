---
nrhp_ref: '83002078'
name: Rock Island Depot
state: oklahoma
county: canadian
city: El Reno
address: 400 W. Wade St.
gers_id: be67217b-9960-4fd3-b0ed-b0eb60ebe1c7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.95898755
lat: 35.53106974
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002078
sculpt: sculpt.py
anchor:
  lon: -97.95898755
  lat: 35.53106974
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d4bbd3f8607d58c07dd92c4d00c44140ceb0ac8f627d58c0957d5704ffc34140bc1a457b617d58c0af415f7afbc341407b9ee4b3617d58c04ad8124dfbc341403b48991e5e7d58c044b63d8befc34140e3923e085c7d58c0195f6a3af1c34140d50627a25f7d58c0c078060dfdc341400a03e0e95f7d58c0a2d524d3fcc34140d4bbd3f8607d58c07dd92c4d00c44140
  bbox:
  - -97.9591407
  - 35.5307478
  - -97.9587422
  - 35.5312592
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002078 — Rock Island Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. Rock Island Depot: solid red brick, 176ft along track, baggage room 22ft wide N end rest 28ft, tile hipped roofs at two levels, wide eaves, arched track-side entry bay with sign, double-sash wood windows stone sills, chimneys. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `be67217b-9960-4fd3-b0ed-b0eb60ebe1c7` v2, rescued Overture candidate (matches file had none/wrong point), area 701.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
matches: no candidates. Rescued nearest dist1.1m area702; identity confident; canteen footprint separate. Anchor = footprint ring vertex-mean (-97.95898755, 35.53106974), never the NRHP point [-97.95887674299996, 35.53104177700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 55.9×12.6 m block on footprint PCA axes (u at -63.3°), hip roof, 1 storey(s).
2. Openings: 9 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: arched_entry, chimney2, sign_band, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 4.6 m / total 7.6 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("rescued candidate") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002078 Rock Island Depot
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: rescued candidate
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. Rock Island Depot: solid red brick, 176ft along track, baggage room 22ft wide N end rest 28ft, tile hipped roofs at two levels, wide eaves, arched track-side entry bay with sign, double-sash wood windows stone sills, chimneys. Model: 1. Massing: footprint-rooted 55.9×12.6 m block on footprint PCA axes (u at -63.3°), hip roof, 1 storey(s). 2. Openings: 9 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: arched_entry, chimney2, sign_band, steps; wall/roof/accent palette from evidence; lettering not mod Match: rescued Overture candidate (matches file had none/wrong point), area 701.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. matches: no candidates. Rescued nearest dist1.1m area702; identity confident; canteen footprint separate. Anchor = footprint ring vertex-mean (-97.95898755, 35.53106974 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 2 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: rescued candidate
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; entry transom light and continuous sill band. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
