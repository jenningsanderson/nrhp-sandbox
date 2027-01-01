---
nrhp_ref: '88001397'
name: Panola High School and Gymnasium
state: oklahoma
county: latimer
city: Panola
address: Off US 270, on the southside of the railroad tracks
gers_id: 5b09af08-afa2-405d-9d86-6ef07df94638
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.214599
lat: 34.928349
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001397.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001397.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001397
sculpt: sculpt.py
anchor:
  lon: -95.214599
  lat: 34.928349
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f000000885d8022bbcd57c05b0bb3d0ce76414065faca28bbcd57c0746d5e8bcc7641400fe7864bb3cd57c02c4bcf4fcc76414015d56c2fb3cd57c0e0466f5dd6764140c1430713b5cd57c0c2ffb16bd6764140806b8203b5cd57c01200d2eddb76414015ec7541b3cd57c0c50666e0db7641408d367d2cb3cd57c0cdc41968e3764140db4136dabbcd57c0262488a9e3764140c41671f0bbcd57c0240f9fcfdb76414054f4d1f3b8cd57c072daf8b8db764140010d8002b9cd57c02136fd7ed6764140141a2dacc0cd57c03fd9deb8d67641408c7b3da9c0cd57c050583dbbd7764140d9b9c4ecc0cd57c00f97c1bdd77641408bc058dfc0cd57c04841a66bdc7641409c983ff0c2cd57c05479967bdc764140ba0d0f06c3cd57c016d632bed476414026570cb2c0cd57c0e11e95acd4764140143136bec0cd57c042959a3dd07641407c6473d5bccd57c0e9633e20d0764140164042debccd57c020f939f4cc764140123933b0c4cd57c0671bc92fcd764140ddafa7c2c4cd57c0d0e4ac99c67641401d03b2d7bbcd57c0b846ba55c6764140ff8de2c1bbcd57c0c0609225ce7641408ebbf726bccd57c0145fed28ce76414046de8321bccd57c0a19dd32cd0764140d1402c9bb9cd57c0d7265f1ad0764140ee9ef29eb9cd57c0cc50cbc5ce764140885d8022bbcd57c05b0bb3d0ce764140
  bbox:
  - -95.215134
  - 34.927928
  - -95.214061
  - 34.928823
publishable: false
footprint_problem: merged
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001397 — Panola High School and Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photo viewed: 1936 Panola high school+gymnasium, single-story essentially rectangular (76x106ft reading) poured concrete painted white, flat roof parapets except arched roof over gym, pilasters exterior, windows by twos reaching ceiling level, recessed entries, Art Deco allusion. Photo: long white block paired tall windows, projecting entry bay.

## Match decision

Chosen GERS `5b09af08-afa2-405d-9d86-6ef07df94638` v4, score 38.6, dist 1.4 m,
area 5255 m², sources Microsoft ML Buildings, evidence ['dist 1.4m'].
score 38.6 dist 1.4m area 5255.1m2 margin 24.5; footprint 96.9x98.9m merged campus far larger than documented ~23x32m - modelled school/gym block portion, flagged merged/too-big. Anchor = footprint ring vertex-mean (-95.214599, 34.928349), never the NRHP point
(-95.21478664099999, 34.927918017000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-17,17]
   v[-13,13], u at -1.0°,
   eave 4.2 m / total 6.4 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.9, 0.89, 0.86, 1] roof [0.45, 0.44, 0.42, 1] accent [0.35, 0.34, 0.32, 1],
   texture stucco.

Gaps/inference: footprint merged campus/too-big; awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("footprint merged: footprint merged campus/too-big") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 88001397 Panola High School and Gymnasium
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: footprint merged: footprint merged campus/too-big
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photo viewed: 1936 Panola high school+gymnasium, single-story essentially rectangular (76x106ft reading) poured concrete painted white, flat roof parapets except arched roof over gym, pilasters exterior, windows by twos reaching ceiling level, recessed entries, Art Deco allusion. Photo: long white block paired tall windows, projecting entry bay. Model: 1. Massing: footprint-rooted rect u[-17,17] v[-13,13], u at -1.0°, eave 4.2 m / total 6.4 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not modell Match: score 38.6, dist 1.4 m, area 5255 m², sources Microsoft ML Buildings, evidence ['dist 1.4m']. score 38.6 dist 1.4m area 5255.1m2 margin 24.5; footprint 96.9x98.9m merged campus far larger than documented ~23x32m - modelled school/gym block portion, flagged merged/too-big. Anchor = footprint ring ver Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint merged: footprint merged campus/too-big
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
