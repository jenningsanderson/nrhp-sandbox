---
nrhp_ref: '83002115'
name: Commerce Building/Hancock Building
state: oklahoma
county: ottawa
city: Miami
address: 103 E. Central
gers_id: 504adba3-4f16-43ce-a433-accb951e4c65
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.876667
lat: 36.874524
eave_height_m: 16.2
total_height_m: 16.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002115.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002115.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002115
sculpt: sculpt.py
anchor:
  lon: -94.876667
  lat: 36.874524
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e70533011ab857c0c588e9e7f26f4240c64d0d341fb857c0a8e507aef26f42401a4c68371fb857c0b178a004ec6f4240acab02b518b857c058a3682fec6f424053a8b8bb18b857c05a907758f26f42409307d8fd19b857c04e588748f26f4240e70533011ab857c0c588e9e7f26f4240
  bbox:
  - -94.876905
  - 36.87439
  - -94.876508
  - 36.8746
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002115 — Commerce Building/Hancock Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos 1-2 viewed: Commerce/Hancock (James/St James Hotel) 100x150ft red-brick complex, five-story Commerce (1918) + three-story Hancock (1917), flat roofs parapeted Flemish-bond brick, five-story facade three vertical window strips floors 2-5 with pilaster mullions/limestone detail, limestone cornices above ground/fifth floors, copper arched entry marquee, three-story facade six paired windows floors 2-3, continuous limestone sill, soldier-course lintels, storefronts ground floor, west side seven window strips.

## Match decision

Chosen GERS `504adba3-4f16-43ce-a433-accb951e4c65` v2, score 34.4, dist 5.6 m,
area 785 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 5.6m'].
score 34.4 dist 5.6m area 785.0m2 margin 26.3; footprint 35.6x22.8m smaller than documented 30.5x45.7m - partial/merged row footprint, flagged too-small; 5+3 story sections modelled within it. Anchor = footprint ring vertex-mean (-94.876667, 36.874524), never the NRHP point
(-94.87662174399998, 36.87464995800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-21.5,14.1]
   v[-14.5,8.3], u at 0.9°,
   eave 16.2 m / total 16.9 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.52, 0.28, 0.21, 1] roof [0.38, 0.36, 0.34, 1] accent [0.84, 0.8, 0.72, 1],
   texture brick.

Gaps/inference: footprint too-small vs documented 100x150ft; awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; entry steps at central door. Addresses judge's largest discrepancy ("footprint too-small: footprint too-small vs documented 100x150ft") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002115 Commerce Building/Hancock Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-small: footprint too-small vs documented 100x150ft
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos 1-2 viewed: Commerce/Hancock (James/St James Hotel) 100x150ft red-brick complex, five-story Commerce (1918) + three-story Hancock (1917), flat roofs parapeted Flemish-bond brick, five-story facade three vertical window strips floors 2-5 with pilaster mullions/limestone detail, limestone cornices above ground/fifth floors, copper arched entry marquee, three-story facade six paired windows floors 2-3 Model: 1. Massing: footprint-rooted rect u[-21.5,14.1] v[-14.5,8.3], u at 0.9°, eave 16.2 m / total 16.9 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering no Match: score 34.4, dist 5.6 m, area 785 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 5.6m']. score 34.4 dist 5.6m area 785.0m2 margin 26.3; footprint 35.6x22.8m smaller than documented 30.5x45.7m - partial/merged row footprint, flagged too-small; 5+3 story sections modelled within it. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (16 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-small: footprint too-small vs documented 100x150ft
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
