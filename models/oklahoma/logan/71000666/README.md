---
nrhp_ref: '71000666'
name: Carnegie Library
state: oklahoma
county: logan
city: Guthrie
address: Oklahoma Ave. and Ash St.
gers_id: 0d339229-75fc-483c-a037-1b117165fa45
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: identity_held: assumptive nearest 9.8m score
  30.2; footprint piece 168m2 is only part of 62x72ft building (ML split, neighbours
  are other pieces), footprint too-small; awaiting independent judge'
lon: -97.418378
lat: 35.879887
eave_height_m: 7.8
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000666.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000666.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000666
sculpt: sculpt.py
anchor:
  lon: -97.418378
  lat: 35.879887
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000046b64eb7c75a58c077764364a2f0414005dec9a7c75a58c086c0dbcd9df04140719af4adc55a58c0bb7779df9df04140e8120ebdc55a58c0186e0a75a2f0414046b64eb7c75a58c077764364a2f04140
  bbox:
  - -97.41844
  - 35.879816
  - -97.418315
  - 35.879958
publishable: false
footprint_problem: too-small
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
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: identity_held: assumptive nearest 9.8m
    score 30.2; footprint piece 168m2 is only part of 62x72ft building (ML split,
    neighbours are other pieces), footprint too-small; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000666 — Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + photo: brick/stone Carnegie Library 62x72ft, two stories+attic over full ground basement, massive dome ~20ft diameter towers ~50ft over foyer, south pedimented portico four Ionic columns, arched entry+fanlight, tall windows, hipped roof, raised stone basement, broad front steps. Photo viewed.

## Match decision

Chosen GERS `0d339229-75fc-483c-a037-1b117165fa45` v4, score 30.2, dist 9.8 m,
area 168 m², sources Microsoft ML Buildings, evidence ['dist 9.8m'].
identity_held: assumptive nearest 9.8m score 30.2; footprint piece 168m2 is only part of 62x72ft building (ML split, neighbours are other pieces), footprint too-small. Anchor = footprint ring vertex-mean (-97.418378, 35.879887), never the NRHP point
(-97.41838159899999, 35.88004579400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.9×15.5 m block at frame centre (-0.0, -0.0), u at 0°,
   front S, roof hip, eave 7.8 m / total 15.2 m.
2. Openings: 3 front bays, 4 side bays, floors [0, 3.6], window (1.1, 2.2) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.72, 0.58, 0.42, 1] roof [0.45, 0.46, 0.48, 1] accent [0.82, 0.78, 0.68, 1],
   texture brick.

Gaps/inference: model rooted in chosen piece, dome/portico per photo; footprintProblem too-small. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("identity/footprint held: 'identity_held: identity_held: assumptive nearest 9.8m score 30.2; footprint piece 168m2 is only part of 62x72ft building (ML split, neighbours are other p") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 71000666 Carnegie Library
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: assumptive nearest 9.8m score 30.2; footprint piece 168m2 is only part of 62x72ft building (ML split, neighbours are other pieces), footprint too-small; awaiting independent judge'
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: brick/stone Carnegie Library 62x72ft, two stories+attic over full ground basement, massive dome ~20ft diameter towers ~50ft over foyer, south pedimented portico four Ionic columns, arched entry+fanlight, tall windows, hipped roof, raised stone basement, broad front steps. Photo viewed. Model: 1. Massing: footprint-rooted 10.9×15.5 m block at frame centre (-0.0, -0.0), u at 0°, front S, roof hip, eave 7.8 m / total 15.2 m. 2. Openings: 3 front bays, 4 side bays, floors [0, 3.6], window (1.1, 2.2) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in  Match: score 30.2, dist 9.8 m, area 168 m², sources Microsoft ML Buildings, evidence ['dist 9.8m']. identity_held: assumptive nearest 9.8m score 30.2; footprint piece 168m2 is only part of 62x72ft building (ML split, neighbours are other pieces), footprint too-small. Anchor = footprint ring vertex-mean (-9 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 13 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: assumptive nearest 9.8m score 30.2; footprint piece 168m2 is only part of 62x72ft building (ML split, neighbours are other pieces), footprint too-small; awaiting independent judge'
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
