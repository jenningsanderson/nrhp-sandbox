---
nrhp_ref: '12000346'
name: Clay Hall
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 98d01f0c-efdd-4345-bca1-73a09d620cac
overture_version: 2
status: finished
held_reason: null
lon: -97.84711396
lat: 36.393449079999996
eave_height_m: 10.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000346
sculpt: sculpt.py
anchor:
  lon: -97.84711396
  lat: 36.393449079999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003e7cf4e1347658c064ca87a06a32424061bfcc1c377658c022d5c10b6c3242404e65ac91387658c04348cca266324240dd369dae387658c07f94c78965324240ef737cb4387658c0bd4b4e9253324240e30d7a80387658c00c4bf2125232424007d38b35377658c0df4ec7084d324240d957c3ea347658c0c6d8ae754e32424055a18158367658c0b16f82ca533242409d50e339367658c0738ae99d653242403e7cf4e1347658c064ca87a06a324240
  bbox:
  - -97.847211
  - 36.3929759
  - -97.8469777
  - 36.3939223
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000346 — Clay Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1946-59 three-story buff-brick dormitory, limestone trim, flat roof, shallow-U plan (long center block, oblique wings), shaped Mission Revival limestone parapets, regular dormitory windows. Photo viewed (front elevation).

## Match decision

Chosen GERS `98d01f0c-efdd-4345-bca1-73a09d620cac` v2, score rematch, dist named m,
area None m², sources OpenStreetMap, Microsoft ML Buildings. matches-file candidates were small houses west (wrong); rematched in Overture dump to named 'Clay Hall Senior Residences' 21x105m shallow-U footprint south of NRHP point, identity confident by name/form.
Anchor = footprint ring vertex-mean (-97.84711396, 36.393449079999996), never the NRHP point [-97.84746021399997, 36.39561188400006].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.

Heights eave 10.2 m / total 11.2 m from nomination form and photo
proportion. Wall [0.78, 0.66, 0.48, 1], roof [0.5, 0.48, 0.45, 1], accent [0.82, 0.78, 0.68, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 12000346 Clay Hall
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1946-59 three-story buff-brick dormitory, limestone trim, flat roof, shallow-U plan (long center block, oblique wings), shaped Mission Revival limestone parapets, regular dormitory windows. Photo viewed (front elevation). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score rematch, dist named m, area None m², sources OpenStreetMap, Microsoft ML Buildings. matches-file candidates were small houses west (wrong); rematched in Overture dump to named 'Clay Hall Senior Residences' 21x105m shallow-U footprint south of NRHP point, identity confident by name/form. Anchor Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (91 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
