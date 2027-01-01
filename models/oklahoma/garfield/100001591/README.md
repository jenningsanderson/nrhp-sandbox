---
nrhp_ref: '100001591'
name: Security National Bank
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 8ee4dbcd-dfd4-40a2-bf7c-43f5b315f90d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.8803443
lat: 36.396074
eave_height_m: 8.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001591.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001591.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001591
sculpt: sculpt.py
anchor:
  lon: -97.8803443
  lat: 36.396074
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ef40f8ab5b7858c064eb747ba43242403b9b4473537858c064eb747ba4324240703bd972537858c05ce0979fc0324240b9a063ac5b7858c05ce0979fc0324240ef40f8ab5b7858c064eb747ba4324240
  bbox:
  - -97.8805953
  - 36.3956446
  - -97.8800933
  - 36.3965034
footprint_problem: merged
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001591 — Security National Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1961-62 International style bank, documented 150x75ft (45.7x22.9m): black glass/marble first story on slender posts, cantilevered second story of blue porcelain-enamel panels between aluminum mullions, center entry with canopy. Photos viewed (north elevation, aerial).

## Match decision

Chosen GERS `8ee4dbcd-dfd4-40a2-bf7c-43f5b315f90d` v2, score 90.0, dist 0.0 m,
area 4269.3 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in but footprint 45x95m/4269m2 merged southward with downtown block; modelled documented 45x23m bank in north portion of footprint, footprint_problem merged.
Anchor = footprint ring vertex-mean (-97.8803443, 36.396074), never the NRHP point [-97.88031999999998, 36.39641000000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.
5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("merged downtown footprint, bank subset only; windows detached/offset from modelled block in render") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 8.8 m / total 9.2 m from nomination form and photo
proportion. Wall [0.35, 0.55, 0.68, 1], roof [0.4, 0.42, 0.45, 1], accent [0.08, 0.09, 0.11, 1], texture glass.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 100001591 Security National Bank
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: merged downtown footprint, bank subset only; windows detached/offset from modelled block in render
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1961-62 International style bank, documented 150x75ft (45.7x22.9m): black glass/marble first story on slender posts, cantilevered second story of blue porcelain-enamel panels between aluminum mullions, center entry with canopy. Photos viewed (north elevation, aerial). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 4269.3 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in but footprint 45x95m/4269m2 merged southward with downtown block; modelled documented 45x23m bank in north portion of footprint, footprint_problem merged. Anchor = footprint ring vertex-mean (-97 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (20 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/2/3/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: merged downtown footprint, bank subset only; windows detached/offset from modelled block in render
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
