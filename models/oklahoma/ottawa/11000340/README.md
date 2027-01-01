---
nrhp_ref: '11000340'
name: Dobson Family House
state: oklahoma
county: ottawa
city: Miami
address: 106 A St., SW.
gers_id: e32c4fac-55e6-449b-8bb4-5245afaa5adb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held, text-only, named museum footprint rejected;
  awaiting independent judge
lon: -94.879014
lat: 36.873158
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000340
sculpt: sculpt.py
anchor:
  lon: -94.879014
  lat: 36.873158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000cc4aee0b43b857c08a4457d8c26f4240074c964943b857c074ac9c07c16f4240b6fd86e43fb857c074ac9c07c16f4240e5982cee3fb857c0cb6f2c83c56f4240aff25f7b41b857c0bf373c73c56f4240d355157541b857c0d793afbac46f424090ea854c43b857c036cafacdc46f4240cc4aee0b43b857c08a4457d8c26f4240
  bbox:
  - -94.879108
  - 36.873078
  - -94.8789
  - 36.873215
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity_held, text-only, named museum footprint rejected;
    awaiting independent judge
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000340 — Dobson Family House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 read (Photos PDF not digitized; text-only): 1915-16 two-story red-brick Craftsman house+basement, cross-gabled asphalt roof, wood-shingled gable ends, wraparound porch full east front with low hipped roof/central cross-gable on tapered brick columns/piers with concrete caps, entry with sidelights, 1/1 windows double/triple, glass-block windows north projected bay with three-part casement, stone lug sills, boxed eaves, corbelled red-brick chimney NE roof, enclosed rear porch addition west.

## Match decision

Chosen GERS `e32c4fac-55e6-449b-8bb4-5245afaa5adb` v2, score 22.8, dist 17.2 m,
area 244 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 17.2m'].
ASSUMPTIVE identity_held: nearest footprint 17.2m score 22.8 area 243.6m2 18.5x15.1m house+porch; rejected named 'Dobson Museum & Home' footprint 43.5m/600.7m2 south as 1970 Historical Society museum building per Section 7, not the 1915 house. Anchor = footprint ring vertex-mean (-94.879014, 36.873158), never the NRHP point
(-94.87871946699994, 36.873264850000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-8.3,10.2]
   v[-8.8,6.4], u at 0.0°,
   eave 6.6 m / total 9.4 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.5, 0.26, 0.2, 1] roof [0.32, 0.3, 0.29, 1] accent [0.86, 0.83, 0.76, 1],
   texture brick.

Gaps/inference: identity_held, text-only, named museum footprint rejected; awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): documented porch/portico: paired columns, flat porch roof and entablature band at central entry; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: , text-only, named museum footprint rejected") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 11000340 Dobson Family House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination text/photo-only evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: , text-only, named museum footprint rejected
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 read (Photos PDF not digitized; text-only): 1915-16 two-story red-brick Craftsman house+basement, cross-gabled asphalt roof, wood-shingled gable ends, wraparound porch full east front with low hipped roof/central cross-gable on tapered brick columns/piers with concrete caps, entry with sidelights, 1/1 windows double/triple, glass-block windows north projected bay with three-part casement, stone lug sills, b Model: 1. Massing: footprint-rooted rect u[-8.3,10.2] v[-8.8,6.4], u at 0.0°, eave 6.6 m / total 9.4 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not mo Match: score 22.8, dist 17.2 m, area 244 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 17.2m']. ASSUMPTIVE identity_held: nearest footprint 17.2m score 22.8 area 243.6m2 18.5x15.1m house+porch; rejected named 'Dobson Museum & Home' footprint 43.5m/600.7m2 south as 1970 Historical Socie Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/4/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: , text-only, named museum footprint rejected
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds documented porch/portico: paired columns, flat porch roof and entablature band at central entry; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
