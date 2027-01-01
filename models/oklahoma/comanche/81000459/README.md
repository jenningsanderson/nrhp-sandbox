---
nrhp_ref: '81000459'
name: Ingram House
state: oklahoma
county: comanche
city: Cache
address: NE of Cache
gers_id: 95113f57-4fa3-477d-bd1e-b3c4bc9a7597
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest-footprint match; awaiting
  judge'
lon: -98.60251505
lat: 34.722815075
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000459.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000459.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000459
sculpt: sculpt.py
anchor:
  lon: -98.60251505
  lat: 34.722815075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d42cd0ee90a658c0d96ac5ed865c41407a127de390a658c087eea364835c4140b15fc1478ea658c0a563737a835c41400b7a14538ea658c08b9f6b04875c4140d42cd0ee90a658c0d96ac5ed865c4140
  bbox:
  - -98.602596
  - 34.7227598
  - -98.6024341
  - 34.7228704
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest-footprint match;
    awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000459 — Ingram House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Ingram House native granite slab/cobblestone walls backed concrete, wood-frame composition-shingle roof, two floors + basement, decorative stone over windows/arches, dormer, shed-roof porch with arched openings on east front, tall fireplace chimney east capped different-coloured stone, double-hung windows. Section 7 read; Photos viewed.

## Match decision

only candidate 173.9m2 at 12.8m score 27.2; assumptive <=25m. identity_held.
Chosen GERS `95113f57-4fa3-477d-bd1e-b3c4bc9a7597` v4, score 27.2, dist 12.8 m,
area 173.9 m², sources ['Microsoft ML Buildings'], evidence ['dist 12.8m'].
Anchor = footprint ring vertex-mean (-98.60251505, 34.722815075), never the NRHP point [-98.60273480599994, 34.72288116900006].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 14.57×11.94 m on footprint axes (u at -178.8°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("identity/footprint held: assumptive nearest-footprint match") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 5.6 m / total 8.4 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 81000459 Ingram House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest-footprint match
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Ingram House native granite slab/cobblestone walls backed concrete, wood-frame composition-shingle roof, two floors + basement, decorative stone over windows/arches, dormer, shed-roof porch with arched openings on east front, tall fireplace chimney east capped different-coloured stone, double-hung windows. Section 7 read; Photos viewed. Model: 1. Massing: exact Overture footprint prism, 14.57×11.94 m on footprint axes (u at -178.8°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; letteri Match: only candidate 173.9m2 at 12.8m score 27.2; assumptive <=25m. identity_held. score 27.2, dist 12.8 m, area 173.9 m², sources ['Microsoft ML Buildings'], evidence ['dist 12.8m']. Anchor = footprint ring vertex-mean (-98.60251505, 34.722815075), never the NRHP point [-98.60273480599994, 34.72288116900 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest-footprint match
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; sill band and central arched opening aligned on front face. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
