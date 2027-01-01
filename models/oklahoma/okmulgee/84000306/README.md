---
nrhp_ref: '84000306'
name: Eastside Baptist Church
state: oklahoma
county: okmulgee
city: Okmulgee
address: 219 N. Osage Ave.
gers_id: ed86fec5-81af-4361-a4ec-19fb2244cae0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held (ambiguous candidates, height
  convergence)
lon: -95.95840475
lat: 35.62575315
eave_height_m: 7.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000306
sculpt: sculpt.py
anchor:
  lon: -95.95840475
  lat: 35.62575315
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000da441ca155fd57c03c725aa615d04140d428249955fd57c0932fb2ae1bd041408685a46057fd57c0392c68b51bd041408ca19c6857fd57c0e36e10ad15d04140da441ca155fd57c03c725aa615d04140
  bbox:
  - -95.95846
  - 35.6256607
  - -95.9583495
  - 35.6258456
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held (ambiguous candidates, height
    convergence)
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000306 — Eastside Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. 1921 Eastside Baptist: 2-storey red brick + raised basement, gently pitched hip roof domed cupola centre, 2-storey pedimented portico W (and N) 4 columns on brick pedestals, paired 1/1 windows 5 bays/floor, Gothic-arched entry window, 10 entry steps. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `ed86fec5-81af-4361-a4ec-19fb2244cae0` v2, score 19.3, dist 20.7 m, area 200.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
3 candidates ~20m ambiguous; nearest rejected (h3.5 house-like); chosen 200m2 h6.05 10x20m by height/form convergence, identity_held. Anchor = footprint ring vertex-mean (-95.95840475, 35.62575315), never the NRHP point [-95.95854006299999, 35.62602039500007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.4×9.8 m block on footprint PCA axes (u at 89.5°), hip roof, 2 storey(s).
2. Openings: 5 front bays, 5 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: portico_tall, cupola_dome, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 7.8 m / total 10.0 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("identity/footprint held: identity_held (ambiguous candidates, height convergence)") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84000306 Eastside Baptist Church
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held (ambiguous candidates, height convergence)
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. 1921 Eastside Baptist: 2-storey red brick + raised basement, gently pitched hip roof domed cupola centre, 2-storey pedimented portico W (and N) 4 columns on brick pedestals, paired 1/1 windows 5 bays/floor, Gothic-arched entry window, 10 entry steps. Model: 1. Massing: footprint-rooted 20.4×9.8 m block on footprint PCA axes (u at 89.5°), hip roof, 2 storey(s). 2. Openings: 5 front bays, 5 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: portico_tall, cupola_dome, steps; wall/roof/accent palette from evidence; lettering not modelled. Match: score 19.3, dist 20.7 m, area 200.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. 3 candidates ~20m ambiguous; nearest rejected (h3.5 house-like); chosen 200m2 h6.05 10x20m by height/form convergence, identity_held. Anchor = footprint ring vertex-mean (-95.95840475, 35.62575315), never th Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held (ambiguous candidates, height convergence)
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
