---
nrhp_ref: '82003671'
name: Oklahoma, New Mexico and Pacific Railroad Depot
state: oklahoma
county: carter
city: Ardmore
address: N. Washington and NE. 3rd
gers_id: 92e0e67c-9449-47ba-af5a-e935dae5d698
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: REJECT nearest 53m2
  and 177m2 fragments; chosen 606m2 dist 23.7m, ~56m long matches 185ft. Identity_held:
  reassigned by size convergence.'
lon: -97.12746925
lat: 34.1763801
eave_height_m: 7.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003671.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003671.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003671
sculpt: sculpt.py
anchor:
  lon: -97.12746925
  lat: 34.1763801
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000775c9e18234858c05c0aa3b49216414090c18a532d4858c0776dca7097164140faa2f3d02d4858c0f01f668a94164140e23d0796234858c0d4bc3ece8f164140775c9e18234858c05c0aa3b492164140
  bbox:
  - -97.1277964
  - 34.1762636
  - -97.1271421
  - 34.1764966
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
    noted, iteration continues; awaiting independent judge; identity_held: REJECT
    nearest 53m2 and 177m2 fragments; chosen 606m2 dist 23.7m, ~56m long matches 185ft.
    Identity_held: reassigned by size convergence.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003671 — Oklahoma, New Mexico and Pacific Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Ringling Road depot: two-story main section + one-story freight extension, red brick 185x32 ft, concrete entablature, paired double-hung windows stone lintels, five bays main section N/S, bay ticket projection north, deep bracketed wooden eave between stories, freight doors, stone RINGLING ROAD STATION insert (lettering not modelled). Photos viewed.

## Match decision

Chosen GERS `92e0e67c-9449-47ba-af5a-e935dae5d698` v4, score 16.3, dist 23.7 m,
area 606.5 m², sources Microsoft ML Buildings. REJECT nearest 53m2 and 177m2 fragments; chosen 606m2 dist 23.7m, ~56m long matches 185ft. Identity_held: reassigned by size convergence.
Anchor = footprint ring vertex-mean (-97.12746925, 34.17638010), never the NRHP point
(-97.12690758899998, 34.176439465000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted 59.7×10.2 m frame on footprint axes (u at -15.5°),
   roof/tower massing per nomination (flat).
2. Openings/features: 9-bay front / 3-bay sides, 2 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: identity_held: REJECT nearest 53m2 and 177m2 fragments; chosen 606m2 dist 23.7m, ~56m long matches 185ft. Identity_held: reassigned by size convergence.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 7.4 m / total 8.6 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 82003671 Oklahoma, New Mexico and Pacific Railroad Depot
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: REJECT nearest 53m2 and 177m2 fragments; chosen 606m2 dist 23.7m, ~56m long matches 185ft. Identity_held: reassigned by size convergence.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Ringling Road depot: two-story main section + one-story freight extension, red brick 185x32 ft, concrete entablature, paired double-hung windows stone lintels, five bays main section N/S, bay ticket projection north, deep bracketed wooden eave between stories, freight doors, stone RINGLING ROAD STATION insert (lettering not modelled). Photos viewed. Model: 1. Massing: footprint-rooted 59.7×10.2 m frame on footprint axes (u at -15.5°), roof/tower massing per nomination (flat). 2. Openings/features: 9-bay front / 3-bay sides, 2 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as do Match: score 16.3, dist 23.7 m, area 606.5 m², sources Microsoft ML Buildings. REJECT nearest 53m2 and 177m2 fragments; chosen 606m2 dist 23.7m, ~56m long matches 185ft. Identity_held: reassigned by size convergence. Anchor = footprint ring vertex-mean (-97.12746925, 34.17638010), never the NRHP point (-97 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 6 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: REJECT nearest 53m2 and 177m2 fragments; chosen 606m2 dist 23.7m, ~56m long matches 185ft. Identity_held: reassigned by size convergence.
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
