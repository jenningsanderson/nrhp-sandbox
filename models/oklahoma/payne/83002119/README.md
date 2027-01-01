---
nrhp_ref: '83002119'
name: Selph Building
state: oklahoma
county: payne
city: Stillwater
address: 119 W. 7th Ave.
gers_id: b1477feb-0c71-4997-a55e-c76a6b651b6b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held reassigned by name+documented
  dimensions
lon: -97.0596308
lat: 36.11428792
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002119
sculpt: sculpt.py
anchor:
  lon: -97.0596308
  lat: 36.11428792
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bf85d09cd04358c0516b9a779c0e4240bf6ec78ad04358c0b1266085a50e42403c003d68d14358c0dba50d87a50e4240dce0fa66d14358c0ec2f606e9c0e4240bf85d09cd04358c0516b9a779c0e4240
  bbox:
  - -97.0596562
  - 36.1141489
  - -97.0596034
  - 36.1144265
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held reassigned by name+documented
    dimensions
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002119 — Selph Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held reassigned by name+documented dimensions. No judge scores claimed; awaiting independent judge.

## Evidence

Selph Building 18ft storefront, 85ft deep first floor, second floor 30ft deep, aluminum storefront/entresol windows being restored to original, two-story brick commercial. Text read, photo viewed in Hoke group (left lower block).

## Match decision

Chosen GERS `b1477feb-0c71-4997-a55e-c76a6b651b6b` v1, score 58.1, dist 6.9 m,
area 139.0 m², sources ['OpenStreetMap']. named 'Selph Building' 139.0m2 5x31m = 18ft storefront x 85ft+ depth; point-in footprint is Hoke lot - identity_held reassignment by name+size.
Anchor = footprint ring vertex-mean (-97.05963080, 36.11428792), never the NRHP point
(-97.05952870699997, 36.114311576000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.7×4.7 m block on footprint axes
   (u at 269.6°, front at +v bearing 180°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 7.6 m / total 8.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band. Addresses judge's largest discrepancy ("identity/footprint held: reassigned by name+documented dimensions") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002119 Selph Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: reassigned by name+documented dimensions
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Selph Building 18ft storefront, 85ft deep first floor, second floor 30ft deep, aluminum storefront/entresol windows being restored to original, two-story brick commercial. Text read, photo viewed in Hoke group (left lower block). Model: 1. Massing: footprint-rooted 30.7×4.7 m block on footprint axes (u at 269.6°, front at +v bearing 180°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 58.1, dist 6.9 m, area 139.0 m², sources ['OpenStreetMap']. named 'Selph Building' 139.0m2 5x31m = 18ft storefront x 85ft+ depth; point-in footprint is Hoke lot - identity_held reassignment by name+size. Anchor = footprint ring vertex-mean (-97.05963080, 36.11428792), never the NRHP point (-97 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: reassigned by name+documented dimensions
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Selph Building 18ft storefront, 85ft deep first floor, second floor 30ft deep, aluminum storefront/entresol windows being restored to original, two-story brick commercial. Text read, photo viewed in Hoke group (left lower block). Selph Building 18ft storefront, 85ft deep first floor, second floor 30ft deep, aluminum Stage-5 fix components: storefront (evidence-supported: storefront; unsupported/generic: none); triangles 296->338, bbox [5.3, 8.4, 31.1]->[5.3, 8.4, 31.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
