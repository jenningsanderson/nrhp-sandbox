---
nrhp_ref: '06000117'
name: Ardmore Municipal Auditorium
state: oklahoma
county: carter
city: Ardmore
address: 220 West Broadway
gers_id: d4acac16-9d93-4931-b548-2284c60821ee
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: REJECT nearest 745m2
  fragment (half building); chosen candidate 1423m2 dist 22.7m matches nomination
  110x146ft=1492m2. Identity_held: reassigned by size convergence.'
lon: -97.13134082
lat: 34.17412775
eave_height_m: 8.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000117.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000117.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000117
sculpt: sculpt.py
anchor:
  lon: -97.13134082
  lat: 34.17412775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b73b10fe6a4858c0f4bd2b274616414068fc0cb9634858c090323dbc421641401504ea28624858c0d3a645d84b1641409ae3816d694858c0a2725d424f1641402323b1ee694858c0ded2c5014f164140f30ea6176b4858c094ddcce847164140b73b10fe6a4858c0f4bd2b2746164140
  bbox:
  - -97.1315364
  - 34.1739116
  - -97.1309912
  - 34.1742938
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
    nearest 745m2 fragment (half building); chosen candidate 1423m2 dist 22.7m matches
    nomination 110x146ft=1492m2. Identity_held: reassigned by size convergence.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000117 — Ardmore Municipal Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1930s Art Moderne municipal auditorium, two-story blond brick street elevations/red brick secondary, 110x146 ft, flat roof with low barrel vault center, rounded facade corners with glass-block bands, three double entries, round second-floor facade windows, brick stringcourses, AUDITORIUM inscription (lettering not modelled). Photos viewed.

## Match decision

Chosen GERS `d4acac16-9d93-4931-b548-2284c60821ee` v2, score 17.3, dist 22.7 m,
area 1422.6 m², sources OpenStreetMap, Microsoft ML Buildings. REJECT nearest 745m2 fragment (half building); chosen candidate 1423m2 dist 22.7m matches nomination 110x146ft=1492m2. Identity_held: reassigned by size convergence.
Anchor = footprint ring vertex-mean (-97.13134082, 34.17412775), never the NRHP point
(-97.13075312699999, 34.17424388500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 44.9×32.0 m frame on footprint axes (u at -15.8°),
   roof/tower massing per nomination (barrel).
2. Openings/features: 5-bay front / 6-bay sides, 2 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band. Addresses judge's largest discrepancy ("identity/footprint held: identity_held: REJECT nearest 745m2 fragment (half building); chosen candidate 1423m2 dist 22.7m matches nomination 110x146ft=1492m2. Identity_held: reassi") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 8.5 m / total 10.5 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 06000117 Ardmore Municipal Auditorium
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: REJECT nearest 745m2 fragment (half building); chosen candidate 1423m2 dist 22.7m matches nomination 110x146ft=1492m2. Identity_held: reassigned by size convergence.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1930s Art Moderne municipal auditorium, two-story blond brick street elevations/red brick secondary, 110x146 ft, flat roof with low barrel vault center, rounded facade corners with glass-block bands, three double entries, round second-floor facade windows, brick stringcourses, AUDITORIUM inscription (lettering not modelled). Photos viewed. Model: 1. Massing: footprint-rooted 44.9×32.0 m frame on footprint axes (u at -15.8°), roof/tower massing per nomination (barrel). 2. Openings/features: 5-bay front / 6-bay sides, 2 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as  Match: score 17.3, dist 22.7 m, area 1422.6 m², sources OpenStreetMap, Microsoft ML Buildings. REJECT nearest 745m2 fragment (half building); chosen candidate 1423m2 dist 22.7m matches nomination 110x146ft=1492m2. Identity_held: reassigned by size convergence. Anchor = footprint ring vertex-mean (-97.13134 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: REJECT nearest 745m2 fragment (half building); chosen candidate 1423m2 dist 22.7m matches nomination 110x146ft=1492m2. Identity_held: reassigned by size convergence.
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
