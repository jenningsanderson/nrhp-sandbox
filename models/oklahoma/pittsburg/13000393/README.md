---
nrhp_ref: '13000393'
name: International Temple, Supreme Assembly, Order of the Rainbow for Girls
state: oklahoma
county: pittsburg
city: McAlester
address: 315 E. Carl Albert Pkwy.
gers_id: e0f6b100-89ef-440b-ad0b-c98c6d7df049
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: exact-name candidate e0f6b100 score 25.0 name-sim
  1.00 area 775.7, dist 185.9m because NRHP point is ~212m north of building; address
  315 E Carl Albert + flanked west by Federal Building (00000242) converges. Nearest
  small/school candidates rejected. identity_held for point offset only. Awaiting
  independent judge.'
lon: -95.76481565
lat: 34.93246782
eave_height_m: 10.5
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000393.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000393.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000393
sculpt: sculpt.py
anchor:
  lon: -95.76481565
  lat: 34.93246782
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000ba56314bf1f057c009dd25715677414008af5ddaf0f057c0f7578ffb567741403231a715f0f057c0dd1dbef15a77414014fe56fcf0f057c06c34ca445b77414050d72489eff057c0ab81412d617741406cb3b112f3f057c03f69f2de62774140b3035372f3f057c0ce8536a561774140b3902518f3f057c0a5aa645b6177414042a49531f4f057c036a506e45c774140e8fc6f80f4f057c0fa449e245d77414071afcc5bf5f057c014ad81525977414071afcc5bf5f057c0971b0c75587741401e1032daf4f057c0080500225877414042a49531f4f057c0205b3bf658774140efdc20fff1f057c0741717fd57774140a211c715f2f057c02de11ae95677414001a7d2aaf1f057c075ef3c4c56774140ba56314bf1f057c009dd257156774140
  bbox:
  - -95.7649755
  - 34.9323211
  - -95.7646201
  - 34.9327048
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: exact-name candidate e0f6b100 score
    25.0 name-sim 1.00 area 775.7, dist 185.9m because NRHP point is ~212m north of
    building; address 315 E Carl Albert + flanked west by Federal Building (00000242)
    converges. Nearest small/school candidates rejected. identity_held for point offset
    only. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000393 — International Temple, Supreme Assembly, Order of the Rainbow for Girls

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1950-51 buff-brick International Temple, flat roof, brick foundation, three-story center section with matching two-story side wings, prominent half-circular bowed end wings with seven-part fenestration, ribbon/awning windows, stone copings/sills, red granite columns, green marble panels, glazed double entrance with transom, front patio/stairs; Photos PDF 1 page viewed + Section 7.

## Match decision

Chosen GERS `e0f6b100-89ef-440b-ad0b-c98c6d7df049` v3, score 25.0, dist 185.9 m,
area 775.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. exact-name candidate e0f6b100 score 25.0 name-sim 1.00 area 775.7, dist 185.9m because NRHP point is ~212m north of building; address 315 E Carl Albert + flanked west by Federal Building (00000242) converges. Nearest small/school candidates rejected. identity_held for point offset only.
Anchor = footprint ring vertex-mean (-95.76481565, 34.93246782), never the NRHP point [-95.76497778099997, 34.93438218600005].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-13.76,25.68] v[-14.96,11.94] m on footprint axes
   (u at 67.9°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.
5. Judge fix (stage 5): ribbon/clerestory glazing band across front; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("identity/footprint held: exact-name candidate e0f6b100 score 25.0 name-sim 1.00 area 775.7, dist 185.9m because NRHP point is ~212m north of building; address 315 E Carl Albert + f") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 10.5 m / total 11.2 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 13000393 International Temple, Supreme Assembly, Order of the Rainbow for Girls
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: exact-name candidate e0f6b100 score 25.0 name-sim 1.00 area 775.7, dist 185.9m because NRHP point is ~212m north of building; address 315 E Carl Albert + flanked west by Federal Building (00000242) converges. Nearest small/school candidates rejected. identity_held for point offset only. Awaiting independent judge.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1950-51 buff-brick International Temple, flat roof, brick foundation, three-story center section with matching two-story side wings, prominent half-circular bowed end wings with seven-part fenestration, ribbon/awning windows, stone copings/sills, red granite columns, green marble panels, glazed double entrance with transom, front patio/stairs; Photos PDF 1 page viewed + Section 7. Model: 1. Massing: footprint-rooted rect u[-13.76,25.68] v[-14.96,11.94] m on footprint axes (u at 67.9°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 25.0, dist 185.9 m, area 775.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. exact-name candidate e0f6b100 score 25.0 name-sim 1.00 area 775.7, dist 185.9m because NRHP point is ~212m north of building; address 315 E Carl Albert + flanked west by Federal Building (00000242) converge Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: exact-name candidate e0f6b100 score 25.0 name-sim 1.00 area 775.7, dist 185.9m because NRHP point is ~212m north of building; address 315 E Carl Albert + flanked west by Federal Building (00000242) converges. Nearest small/school candidates rejected. identity_held for point offset only. Awaiting independent judge.
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds ribbon/clerestory glazing band across front; entry transom light and continuous sill band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
