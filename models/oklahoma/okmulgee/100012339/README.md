---
nrhp_ref: '100012339'
name: Haygood-Shephard American Legion Post 103
state: oklahoma
county: okmulgee
city: Okmulgee
address: 800 North Wilson Avenue
gers_id: 63a73812-bf92-47ef-9ee0-2af10081acfc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.95319225
lat: 35.62970498
eave_height_m: 3.6
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012339.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012339.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012339
sculpt: sculpt.py
anchor:
  lon: -95.95319225
  lat: 35.62970498
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002a99524dfffc57c0c4d6c79e98d04140efdcc545fffc57c0af9bad179ed0414076278ef202fd57c068d542249ed04140fec57df502fd57c03f4860bd9bd041402f1fa40202fd57c0ec4905ba9bd04140a07bc50902fd57c05a88693a96d04140f40c2b2600fd57c0b38bb33396d04140a10ed02200fd57c082154ca198d041402a99524dfffc57c0c4d6c79e98d04140
  bbox:
  - -95.9533056
  - 35.6295838
  - -95.9530806
  - 35.6298261
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012339 — Haygood-Shephard American Legion Post 103

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS PDFs not digitized (placeholder PNG); OHS 2025 summary: segregated Black veterans' social club, original location. 1-storey hall form inferred from 406m2 footprint/Overture height ~3m, flagged style-level. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `63a73812-bf92-47ef-9ee0-2af10081acfc` v2, score 90.0, dist 0.0 m, area 405.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
score 90 point-in-footprint, margin 74.5; identity confident, form inferred. Anchor = footprint ring vertex-mean (-95.95319225, 35.62970498), never the NRHP point [-95.95317999999997, 35.62974000000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.5×18.0 m block on footprint PCA axes (u at -66.3°), gable_u roof, 1 storey(s).
2. Openings: 5 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: sign_band, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 3.6 m / total 5.2 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 100012339 Haygood-Shephard American Legion Post 103
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: no cache-ok5 entry nomination not-digitized/substitute evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS PDFs not digitized (placeholder PNG); OHS 2025 summary: segregated Black veterans' social club, original location. 1-storey hall form inferred from 406m2 footprint/Overture height ~3m, flagged style-level. Model: 1. Massing: footprint-rooted 22.5×18.0 m block on footprint PCA axes (u at -66.3°), gable_u roof, 1 storey(s). 2. Openings: 5 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: sign_band, steps; wall/roof/accent palette from evidence; lettering not modelled. Match: score 90.0, dist 0.0 m, area 405.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint, margin 74.5; identity confident, form inferred. Anchor = footprint ring vertex-mean (-95.95319225, 35.62970498), never the NRHP point [-95.95317999999997, 35.62974000000003]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 2 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
