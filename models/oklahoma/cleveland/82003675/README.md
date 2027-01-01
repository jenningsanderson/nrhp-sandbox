---
nrhp_ref: '82003675'
name: Beta Theta Pi Fraternity House, The University of Oklahoma
state: oklahoma
county: cleveland
city: Norman
address: 800 S. Chautauqua Ave.
gers_id: f358a5e6-26de-4d00-a2d6-d46e1cb402b7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.45061335
lat: 35.20722252
eave_height_m: 11.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003675.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003675.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003675
sculpt: sculpt.py
anchor:
  lon: -97.45061335
  lat: 35.20722252
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c6ca1e57d95c58c0b9c667b27f9a4140abafae0ad45c58c0954ca9a67f9a414070f32103d45c58c0d2bbc2cc889a4140211c5833d75c58c079b878d3889a4140c2fc1532d75c58c042fba24e8a9a4140618fe44dd95c58c02ab9d4528a9a4140c6ca1e57d95c58c0b9c667b27f9a4140
  bbox:
  - -97.4507654
  - 35.2070206
  - -97.4504402
  - 35.2073463
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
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

# 82003675 — Beta Theta Pi Fraternity House, The University of Oklahoma

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Beta Theta Pi house: three-story limestone Italian Renaissance Revival, 100x45 ft excl kitchen addition, tile roof, monumental semicircular portico full facade height tall columns, steel casements, limestone kitchen addition. Photos viewed.

## Match decision

Chosen GERS `f358a5e6-26de-4d00-a2d6-d46e1cb402b7` v2, score 40.0, dist 0.0 m,
area 966.1 m², sources OpenStreetMap, Microsoft ML Buildings. Score 40.0 dist 0.0m margin 40, 966m2 vs 418m2 main block (footprint includes addition/terraces, too-big). Identity confidence good, footprint_problem merged/too-big.
Anchor = footprint ring vertex-mean (-97.45061335, 35.20722252), never the NRHP point
(-97.45044007699994, 35.20723780700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.9×29.4 m frame on footprint axes (u at 89.7°),
   roof/tower massing per nomination (hip).
2. Openings/features: 7-bay front / 4-bay sides, 3 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("footprint too-big: see match decision") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 11.0 m / total 13.0 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 82003675 Beta Theta Pi Fraternity House, The University of Oklahoma
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint too-big: see match decision
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Beta Theta Pi house: three-story limestone Italian Renaissance Revival, 100x45 ft excl kitchen addition, tile roof, monumental semicircular portico full facade height tall columns, steel casements, limestone kitchen addition. Photos viewed. Model: 1. Massing: footprint-rooted 35.9×29.4 m frame on footprint axes (u at 89.7°), roof/tower massing per nomination (hip). 2. Openings/features: 7-bay front / 4-bay sides, 3 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as docu Match: score 40.0, dist 0.0 m, area 966.1 m², sources OpenStreetMap, Microsoft ML Buildings. Score 40.0 dist 0.0m margin 40, 966m2 vs 418m2 main block (footprint includes addition/terraces, too-big). Identity confidence good, footprint_problem merged/too-big. Anchor = footprint ring vertex-mean (-97.450613 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 win calls, 2 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big: see match decision
footprintProblem: too-big
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
