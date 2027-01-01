---
nrhp_ref: '100010406'
name: St. John's Evangelical Lutheran Church
state: oklahoma
county: canadian
city: Okarche
address: 408 Colorado Ave
gers_id: 66d396f9-62d1-4df1-9160-554da7f1bcaf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.9786896
lat: 35.72479185
eave_height_m: 6.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010406.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010406.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010406
sculpt: sculpt.py
anchor:
  lon: -97.9786896
  lat: 35.72479185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000beeebe74a47e58c001eb820bc3dc414073abd6789f7e58c0f0ada305c3dc4140492c29779f7e58c035d82f33c7dc414001a5a146a17e58c05f57dd34c7dc414001a5a146a17e58c0295888b3c7dc41403c44edc8a27e58c052d735b5c7dc41403c44edc8a27e58c0d6cff643c7dc414088372163a47e58c0ff4ea445c7dc414088372163a47e58c04d62b59ec6dc4140ff0b5fbaa47e58c0dc0830d1c5dc41405e2ba1bba47e58c0a70f13c3c4dc4140f38e5374a47e58c007600322c4dc4140beeebe74a47e58c001eb820bc3dc4140
  bbox:
  - -97.9788045
  - 35.7247016
  - -97.978483
  - 35.7248446
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010406 — St. John's Evangelical Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS PDFs not digitized; OHS 2024: 1922 Late Gothic Revival St John's Lutheran by Roy W. Shaw, 6000sqft, granite cross on lawn. Steep gable, gothic windows, front tower inferred from style, flagged. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `66d396f9-62d1-4df1-9160-554da7f1bcaf` v2, score 90.0, dist 0.0 m, area 410.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
score 90 point-in area410.7 h7.06, margin 65.1; identity confident, form style-level. Anchor = footprint ring vertex-mean (-97.9786896, 35.72479185), never the NRHP point [-97.97861999999998, 35.72480000000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.2×15.7 m block on footprint PCA axes (u at 6.8°), gable_v roof, 1 storey(s).
2. Openings: 3 front bays, 5 side bays per floor, gothic openings per evidence/photo rhythm.
3. Features/materials: tower_corner, cross_front, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 6.0 m / total 10.0 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 100010406 St. John's Evangelical Lutheran Church
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: no cache-ok5 entry nomination not-digitized/substitute evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS PDFs not digitized; OHS 2024: 1922 Late Gothic Revival St John's Lutheran by Roy W. Shaw, 6000sqft, granite cross on lawn. Steep gable, gothic windows, front tower inferred from style, flagged. Model: 1. Massing: footprint-rooted 26.2×15.7 m block on footprint PCA axes (u at 6.8°), gable_v roof, 1 storey(s). 2. Openings: 3 front bays, 5 side bays per floor, gothic openings per evidence/photo rhythm. 3. Features/materials: tower_corner, cross_front, steps; wall/roof/accent palette from evidence; lettering not modelle Match: score 90.0, dist 0.0 m, area 410.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in area410.7 h7.06, margin 65.1; identity confident, form style-level. Anchor = footprint ring vertex-mean (-97.9786896, 35.72479185), never the NRHP point [-97.97861999999998, 35.7248000000000 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds tower/belfry arched opening and pyramidal cap centred on front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
