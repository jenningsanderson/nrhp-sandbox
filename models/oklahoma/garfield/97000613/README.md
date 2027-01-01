---
nrhp_ref: '97000613'
name: Lamerton House
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: dae2cca5-3239-472f-b470-9fa3372373be
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.8951280375
lat: 36.3866783
eave_height_m: 7.6
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000613.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000613.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000613
sculpt: sculpt.py
anchor:
  lon: -97.8951280375
  lat: 36.3866783
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000218c440d4b7958c0957abbca7f314240fd5305fe4b7958c02491c71d803142405ccf6b474c7958c0a861aefb7d314240b73de6a8487958c067028fb97c314240f3cb608c487958c0a8d7778f7d314240f98ed085477958c0494508347d3142400554933b477958c00031ae5d7f314240fdfa7cef4a7958c0e88c83a680314240218c440d4b7958c0957abbca7f314240
  bbox:
  - -97.8952807
  - 36.3866188
  - -97.8949727
  - 36.3867386
footprint_problem: too-small
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000613 — Lamerton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1929-30 Tudor Revival, documented 92x41.5ft: steep side-gable roof, central cross gable over entry porch, tall stepped limestone chimneys, casement groups, dormers, end porch to 1.5-story wing. Photos viewed (north, SE).

## Match decision

Chosen GERS `dae2cca5-3239-472f-b470-9fa3372373be` v1, score 38.9, dist 1.1 m,
area 236.5 m², sources OpenStreetMap. score 38.9 dist 1.1m but footprint 237m2 vs documented 353m2; footprint_problem too-small, identity confident.
Anchor = footprint ring vertex-mean (-97.8951280375, 36.3866783), never the NRHP point [-97.89496616899999, 36.38667646700003].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.
5. Judge fix (stage 5): documented porch/portico: paired columns, flat porch roof and entablature band at central entry; entry steps at central door. Addresses judge's largest discrepancy ("footprint too-small: footprint too-small") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 7.6 m / total 11.8 m from nomination form and photo
proportion. Wall [0.62, 0.42, 0.34, 1], roof [0.4, 0.34, 0.3, 1], accent [0.82, 0.76, 0.64, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 97000613 Lamerton House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-small: footprint too-small
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1929-30 Tudor Revival, documented 92x41.5ft: steep side-gable roof, central cross gable over entry porch, tall stepped limestone chimneys, casement groups, dormers, end porch to 1.5-story wing. Photos viewed (north, SE). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 38.9, dist 1.1 m, area 236.5 m², sources OpenStreetMap. score 38.9 dist 1.1m but footprint 237m2 vs documented 353m2; footprint_problem too-small, identity confident. Anchor = footprint ring vertex-mean (-97.8951280375, 36.3866783), never the NRHP point [-97.89496616899999, 36.38667646700003]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (18 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint too-small: footprint too-small
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds documented porch/portico: paired columns, flat porch roof and entablature band at central entry; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
