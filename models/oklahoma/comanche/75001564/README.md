---
nrhp_ref: '75001564'
name: Beal, Mattie, House
state: oklahoma
county: comanche
city: Lawton
address: 5th St. and Summit Ave.
gers_id: d56d83c2-f5c2-43b7-a4cb-87c3c5535e5c
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: name-convergence match beyond 25m; awaiting
  judge'
lon: -98.39471166000001
lat: 34.59566484
eave_height_m: 8.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001564.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001564.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001564
sculpt: sculpt.py
anchor:
  lon: -98.39471166000001
  lat: 34.59566484
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000fbf900ee439958c0e5c63e12404c414096760f75449958c0e5c63e12404c41403c5cbc69449958c023f197bb3b4c4140859e2864429958c0c4ba4ca83b4c4140859e2864429958c0d50b99863c4c41400eb67d34419958c00b9524743c4c414068d0d03f419958c0b03db324404c4140c6e9dacd429958c09e00d41e404c4140851156be429958c04aa01c60414c4140541454f9439958c07f29a84d414c4140fbf900ee439958c0e5c63e12404c4140
  bbox:
  - -98.3948033
  - 34.5955706
  - -98.3946048
  - 34.5957451
publishable: false
footprint_problem: none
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
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: name-convergence match beyond 25m;
    awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001564 — Beal, Mattie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Mattie Beal house 1907-09, basement+attic four-story 14-room Colonial/plantation, gray stucco with multicoloured Wichita sand, red tile roof, classic circular entrance portico on two-story Corinthian columns, ornate stone window cornices/iron grilles, porte-cochere left side, rear barn/garage (not modelled). Section 7 read; Photos viewed (exterior+interior stair).

## Match decision

Named candidate 'Historic Mattie Beal Home' 277.4m2 at 27.7m, score 25.4, name-sim 0.52, margin 13.1 over unnamed neighbour; chosen by name convergence. identity_held.
Chosen GERS `d56d83c2-f5c2-43b7-a4cb-87c3c5535e5c` v2, score 25.4, dist 27.7 m,
area 277.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ["name-sim 0.52 'Historic Mattie Beal Home'"].
Anchor = footprint ring vertex-mean (-98.39471166000001, 34.59566484), never the NRHP point [-98.39510343199998, 34.59560046000007].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 19.32×17.98 m on footprint axes (u at -89.0°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course. Addresses judge's largest discrepancy ("identity/footprint held: name-convergence match beyond 25m") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 8.2 m / total 10.6 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 75001564 Beal, Mattie, House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: name-convergence match beyond 25m
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Mattie Beal house 1907-09, basement+attic four-story 14-room Colonial/plantation, gray stucco with multicoloured Wichita sand, red tile roof, classic circular entrance portico on two-story Corinthian columns, ornate stone window cornices/iron grilles, porte-cochere left side, rear barn/garage (not modelled). Section 7 read; Photos viewed (exterior+interior stair). Model: 1. Massing: exact Overture footprint prism, 19.32×17.98 m on footprint axes (u at -89.0°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; letterin Match: Named candidate 'Historic Mattie Beal Home' 277.4m2 at 27.7m, score 25.4, name-sim 0.52, margin 13.1 over unnamed neighbour; chosen by name convergence. identity_held. score 25.4, dist 27.7 m, area 277.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ["name-sim 0.52 'Historic Matt Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (14 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: name-convergence match beyond 25m
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
