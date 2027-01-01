---
nrhp_ref: '92001833'
name: Champlin, H. H., House
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 3127152e-8bb5-4121-9fea-b84c4cfb05d5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held
lon: -97.89337626666666
lat: 36.390370366666666
eave_height_m: 7.8
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001833.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001833.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001833
sculpt: sculpt.py
anchor:
  lon: -97.89337626666666
  lat: 36.390370366666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c681fc112b7958c0d43d5700f8314240ea6ee8772b7958c0d46b6924f8314240c1dbcd9d2a7958c0600e7162fe314240b95741672d7958c06050f05eff3142409bf6de292e7958c098d7b6cdf931424059d6a2aa2e7958c09200dafbf93142406b6fa6f82e7958c03a1d6dc1f731424006651a4d2e7958c0c97b3084f7314240a62b33002f7958c0e94a5f63f23142405a97bfe72c7958c08429caa5f1314240789961a32c7958c09bef969af33142404fef3db72b7958c07819b446f3314240c681fc112b7958c0d43d5700f8314240
  bbox:
  - -97.8934937
  - 36.390187
  - -97.8932261
  - 36.3906058
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001833 — Champlin, H. H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1939 Tudor Revival sandstone house, documented 149x55ft, steep side-gable slate roof with cross gables, tall decorated chimneys, oriel/bay windows, truncated castellated towers, entry porch. Photos viewed (east front, south).

## Match decision

Chosen GERS `3127152e-8bb5-4121-9fea-b84c4cfb05d5` v4, score 30.9, dist 9.1 m,
area 718.4 m², sources Microsoft ML Buildings. nearest 9.1m score 30.9, 718m2 vs documented 763m2; size converges, identity_held.
Anchor = footprint ring vertex-mean (-97.89337626666666, 36.390370366666666), never the NRHP point [-97.89357476199996, 36.39044986300007].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.
5. Judge fix (stage 5): documented porch/portico: paired columns, flat porch roof and entablature band at central entry; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: identity_held") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 7.8 m / total 12.4 m from nomination form and photo
proportion. Wall [0.78, 0.68, 0.52, 1], roof [0.38, 0.4, 0.46, 1], accent [0.86, 0.8, 0.68, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 92001833 Champlin, H. H., House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1939 Tudor Revival sandstone house, documented 149x55ft, steep side-gable slate roof with cross gables, tall decorated chimneys, oriel/bay windows, truncated castellated towers, entry porch. Photos viewed (east front, south). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 30.9, dist 9.1 m, area 718.4 m², sources Microsoft ML Buildings. nearest 9.1m score 30.9, 718m2 vs documented 763m2; size converges, identity_held. Anchor = footprint ring vertex-mean (-97.89337626666666, 36.390370366666666), never the NRHP point [-97.89357476199996, 36.39044986300007]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (19 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds documented porch/portico: paired columns, flat porch roof and entablature band at central entry; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
