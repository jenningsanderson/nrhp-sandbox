---
nrhp_ref: '80003261'
name: First State Bank of Indiahoma
state: oklahoma
county: comanche
city: Indiahoma
address: Main St.
gers_id: 8f2a3437-04f8-4f64-8fc2-ffa2986688a4
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive size-convergence match; awaiting
  judge'
lon: -98.75242155000001
lat: 34.61964501666667
eave_height_m: 3.9
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003261
sculpt: sculpt.py
anchor:
  lon: -98.75242155000001
  lat: 34.61964501666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b0ef79b427b058c03bcf8e0a524f4140f1db6b9c28b058c053115d06524f4140aafef79628b058c0374cd98e4e4f41401cee23b726b058c0730866964e4f41403a4ceaba26b058c006d671fc504f4140bc1061b227b058c01e1840f8504f4140b0ef79b427b058c03bcf8e0a524f4140
  bbox:
  - -98.7524787
  - 34.6195849
  - -98.752363
  - 34.6196912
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
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive size-convergence match;
    awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003261 — First State Bank of Indiahoma

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

First State Bank of Indiahoma 1909, 25x38 ft one-story poured-concrete walls plastered/painted white, flat tarred roof, trio of double-sash windows right of front east door, single north window, window+door south, 10x16 ft concrete-block west addition sloping shingle roof, 12-ft ceiling. Section 7 read; Photos viewed.

## Match decision

REJECTED nearest 1017.2m2 block at 19.8m (far oversize for 25x38ft bank); chose 103.1m2 candidate at 22.4m score 17.6 by size convergence. identity_held assumptive.
Chosen GERS `8f2a3437-04f8-4f64-8fc2-ffa2986688a4` v1, score 17.6, dist 22.4 m,
area 103.1 m², sources ['OpenStreetMap'], evidence ['dist 22.4m'].
Anchor = footprint ring vertex-mean (-98.75242155000001, 34.61964501666667), never the NRHP point [-98.75211955799995, 34.61956296500006].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 11.71×10.48 m on footprint axes (u at -89.4°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("identity/footprint held: assumptive size-convergence match") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 3.9 m / total 4.3 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 80003261 First State Bank of Indiahoma
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive size-convergence match
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: First State Bank of Indiahoma 1909, 25x38 ft one-story poured-concrete walls plastered/painted white, flat tarred roof, trio of double-sash windows right of front east door, single north window, window+door south, 10x16 ft concrete-block west addition sloping shingle roof, 12-ft ceiling. Section 7 read; Photos viewed. Model: 1. Massing: exact Overture footprint prism, 11.71×10.48 m on footprint axes (u at -89.4°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; letterin Match: REJECTED nearest 1017.2m2 block at 19.8m (far oversize for 25x38ft bank); chose 103.1m2 candidate at 22.4m score 17.6 by size convergence. identity_held assumptive. score 17.6, dist 22.4 m, area 103.1 m², sources ['OpenStreetMap'], evidence ['dist 22.4m']. Anchor = footprint ring vertex-mean (-98.75 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive size-convergence match
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
