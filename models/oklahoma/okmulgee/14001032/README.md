---
nrhp_ref: '14001032'
name: Kennedy Mansion
state: oklahoma
county: okmulgee
city: Okmulgee
address: 502 S. Okmulgee Ave.
gers_id: e334968b-2f4b-4b6d-ba7e-bb31730dc7f5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held (point typo, assumptive SW-corner
  footprint); photos not digitized
lon: -95.9756879
lat: 35.61846157
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001032.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001032.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001032
sculpt: sculpt.py
anchor:
  lon: -95.9756879
  lat: 35.61846157
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a2b2069472fe57c0978dcef929cf41401ea33cf372fe57c06e0e21f829cf4140d7c5c8ed72fe57c0f240649126cf4140bbcf961870fe57c0ab7af99d26cf414002ad0a1e70fe57c05ca32fce29cf41402b572e0a71fe57c074e5fdc929cf4140de74cb0e71fe57c06c787aa52ccf414054d0a39872fe57c0c57bc49e2ccf4140a2b2069472fe57c0978dcef929cf4140
  bbox:
  - -95.975766
  - 35.6183645
  - -95.9755918
  - 35.61855
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held (point typo, assumptive SW-corner
    footprint); photos not digitized
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14001032 — Kennedy Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 read; Photos PDF not digitized. 1904 Colonial Revival weatherboard house, hipped roof, full-width gable porch on square stone columns with sunburst gable, sidelighted entry, bow window S, Palladian dormers E+N, box windows N, brick chimneys, 2-storey rear addition; carriage house SW not modelled. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `e334968b-2f4b-4b6d-ba7e-bb31730dc7f5` v4, rescued Overture candidate (matches file had none/wrong point), area 251.6 m², sources ['Microsoft ML Buildings'].
matches point lon typo (-95.9156); true coords 35.61861,-95.97528 (SW corner S Okmulgee/W 10th). Chosen 252m2 footprint SW of point dist35m; east-side candidates rejected (across Okmulgee Ave). identity_held assumptive. Anchor = footprint ring vertex-mean (-95.9756879, 35.61846157), never the NRHP point [-95.91563199999996, 35.61893800000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.1×13.9 m block on footprint PCA axes (u at -69.7°), hip roof, 2 storey(s).
2. Openings: 4 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: porch_front, dormers, chimney2, bay_window, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 6.8 m / total 9.6 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: identity_held (point typo, assumptive SW-corner footprint); photos not digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 14001032 Kennedy Mansion
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination text/photo-only evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held (point typo, assumptive SW-corner footprint); photos not digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 read; Photos PDF not digitized. 1904 Colonial Revival weatherboard house, hipped roof, full-width gable porch on square stone columns with sunburst gable, sidelighted entry, bow window S, Palladian dormers E+N, box windows N, brick chimneys, 2-storey rear addition; carriage house SW not modelled. Model: 1. Massing: footprint-rooted 18.1×13.9 m block on footprint PCA axes (u at -69.7°), hip roof, 2 storey(s). 2. Openings: 4 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: porch_front, dormers, chimney2, bay_window, steps; wall/roof/accent palette from evidence; letterin Match: rescued Overture candidate (matches file had none/wrong point), area 251.6 m², sources ['Microsoft ML Buildings']. matches point lon typo (-95.9156); true coords 35.61861,-95.97528 (SW corner S Okmulgee/W 10th). Chosen 252m2 footprint SW of point dist35m; east-side candidates rejected (across Okmulg Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/4/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held (point typo, assumptive SW-corner footprint); photos not digitized
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
