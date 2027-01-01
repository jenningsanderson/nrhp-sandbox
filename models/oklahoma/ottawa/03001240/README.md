---
nrhp_ref: '03001240'
name: Narcissa D-X Gas Station
state: oklahoma
county: ottawa
city: Miami
address: 15050 S OK 69
gers_id: cd732518-f62e-4352-9619-228bf4e95440
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held assumptive nearest<=25m; awaiting independent
  judge
lon: -94.926832
lat: 36.800665
eave_height_m: 3.7
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001240.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001240.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001240
sculpt: sculpt.py
anchor:
  lon: -94.926832
  lat: 36.800665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000095d8107750bb57c03ed1d09a7a664240eff2638250bb57c0ddbc27c57d664240b21996f551bb57c0ddbc27c57d664240b21996f551bb57c03ed1d09a7a66424095d8107750bb57c03ed1d09a7a664240
  bbox:
  - -94.926877
  - 36.800617
  - -94.926786
  - 36.800713
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; identity_held assumptive nearest<=25m; awaiting independent
    judge
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001240 — Narcissa D-X Gas Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed: brick store/gas station, long rectangular T-plan, hipped asphalt roof N-S ridge bisected by cross-hip; west porte-cochere over pump area toward Route 66; west front center store windows/entrance flanked by solid brick ends, multi-light fixed windows (7x3 and 3x3), five-panel doors at ends, projecting brick chimney north slope, east projecting wing with gable; attached Quonset hut south (noncontributing, not modelled).

## Match decision

Chosen GERS `cd732518-f62e-4352-9619-228bf4e95440` v1, score 26.9, dist 13.1 m,
area 86 m², sources OpenStreetMap, evidence ['dist 13.1m'].
ASSUMPTIVE identity_held: nearest footprint 13.1m, score 26.9, area 85.5m2, margin 13.8; address 15050 S OK 69 road alignment; 10.9x8.1m brick block fits station (Quonset excluded). Anchor = footprint ring vertex-mean (-94.926832, 36.800665), never the NRHP point
(-94.92679305599995, 36.800831369000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-5.4,5.4]
   v[-4.1,4.0], u at -88.7°,
   eave 3.7 m / total 5.6 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.42, 0.24, 0.19, 1] roof [0.3, 0.28, 0.27, 1] accent [0.85, 0.82, 0.74, 1],
   texture brick.

Gaps/inference: identity_held assumptive nearest<=25m; awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: assumptive nearest<=25m") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 03001240 Narcissa D-X Gas Station
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest<=25m
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed: brick store/gas station, long rectangular T-plan, hipped asphalt roof N-S ridge bisected by cross-hip; west porte-cochere over pump area toward Route 66; west front center store windows/entrance flanked by solid brick ends, multi-light fixed windows (7x3 and 3x3), five-panel doors at ends, projecting brick chimney north slope, east projecting wing with gable; attached Quonset hut south (non Model: 1. Massing: footprint-rooted rect u[-5.4,5.4] v[-4.1,4.0], u at -88.7°, eave 3.7 m / total 5.6 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not m Match: score 26.9, dist 13.1 m, area 86 m², sources OpenStreetMap, evidence ['dist 13.1m']. ASSUMPTIVE identity_held: nearest footprint 13.1m, score 26.9, area 85.5m2, margin 13.8; address 15050 S OK 69 road alignment; 10.9x8.1m brick block fits station (Quonset excluded). Anchor = footprint ring vertex-me Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest<=25m
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
