---
nrhp_ref: '76001560'
name: Carnegie Library
state: oklahoma
county: comanche
city: Lawton
address: B Ave. and 5th St.
gers_id: f3f27dc7-9ecb-45a4-8bfd-8b040c6ab298
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: small score margin, size-convergence choice;
  awaiting judge; corner entry placed on front face, exact corner from footprint axes
  unverified'
lon: -98.39496923749999
lat: 34.60666615
eave_height_m: 6.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001560.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001560.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001560
sculpt: sculpt.py
anchor:
  lon: -98.39496923749999
  lat: 34.60666615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c3e80313499958c0ce7b52dca74d41409439f130489958c04bf95ae1a74d414076db2a2d489958c09441ff4ea44d4140416c448b479958c04d0b033ba34d414071e2ab1d459958c018546529a34d414071e2ab1d459958c057314bf1a74d414071e2ab1d459958c07e8ae3c0ab4d4140c3e80313499958c07e8ae3c0ab4d4140c3e80313499958c0ce7b52dca74d4140
  bbox:
  - -98.3950851
  - 34.6065418
  - -98.3948435
  - 34.606804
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
    noted, iteration continues; identity_held: small score margin, size-convergence
    choice; awaiting judge; corner entry placed on front face, exact corner from footprint
    axes unverified'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001560 — Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Carnegie Library 1922 modified Federal, originally 52-ft square basement+main floor raised 9 ft, buff-tan brick, white limestone trim, southwest corner entrance guarded by two large columns supporting flat entry canopy, plain tall fenestration, galvanized dentil cornice, 40-ft north addition. Section 7 read; Photos viewed.

## Match decision

score 36.4 at 3.6m, 553.5m2; margin only 3.6 over 2520.5m2 neighbour rejected by size (52ft square+addition vs oversize block). identity_held on margin.
Chosen GERS `f3f27dc7-9ecb-45a4-8bfd-8b040c6ab298` v2, score 36.4, dist 3.6 m,
area 553.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 3.6m'].
Anchor = footprint ring vertex-mean (-98.39496923749999, 34.60666615), never the NRHP point [-98.39480428399997, 34.60678101900004].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 22.14×28.98 m on footprint axes (u at 180.0°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): cornice/parapet cap band with dentil/bracket course. Addresses judge's largest discrepancy ("identity/footprint held: small score margin, size-convergence choice") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 6.2 m / total 7.0 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 76001560 Carnegie Library
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: small score margin, size-convergence choice
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Carnegie Library 1922 modified Federal, originally 52-ft square basement+main floor raised 9 ft, buff-tan brick, white limestone trim, southwest corner entrance guarded by two large columns supporting flat entry canopy, plain tall fenestration, galvanized dentil cornice, 40-ft north addition. Section 7 read; Photos viewed. Model: 1. Massing: exact Overture footprint prism, 22.14×28.98 m on footprint axes (u at 180.0°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; letterin Match: score 36.4 at 3.6m, 553.5m2; margin only 3.6 over 2520.5m2 neighbour rejected by size (52ft square+addition vs oversize block). identity_held on margin. score 36.4, dist 3.6 m, area 553.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 3.6m']. Anchor = footprint ring vertex- Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (15 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: small score margin, size-convergence choice
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds cornice/parapet cap band with dentil/bracket course. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
