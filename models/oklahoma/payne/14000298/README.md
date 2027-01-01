---
nrhp_ref: '14000298'
name: Cross, Hamilton, House
state: oklahoma
county: payne
city: Stillwater
address: 1509 W. 9th
gers_id: b38552ea-3741-4600-bc91-8eb79f8857cc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.07646408
lat: 36.11177492
eave_height_m: 3.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000298.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000298.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000298
sculpt: sculpt.py
anchor:
  lon: -97.07646408
  lat: 36.11177492
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000002767f06e54458c03f8b4a8f4b0e4240cdf22b8ce34458c00902bfa14b0e42401aec9799e34458c0baa0be654e0e4240b568a620e44458c013a4085f4e0e42408b000231e44458c024319cc6510e424013680b63e64458c0f47eedaa510e4240fb0e3455e64458c0786979d44e0e42400eae6f16e54458c084a169e44e0e424002767f06e54458c03f8b4a8f4b0e4240
  bbox:
  - -97.0765617
  - 36.1116809
  - -97.0763884
  - 36.1118706
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000298 — Cross, Hamilton, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; text-led. No judge scores claimed; awaiting independent judge.

## Evidence

Hamilton Cross Farmhouse Colonial Revival, steeply pitched gambrel roof with continuous shed dormer (7 windows: 3 small centre, 2 larger each side), wood clapboard first floor, shingles dormer/second, symmetrical north facade central door under front-gable porch pediment on columns, paired 1/1 windows, exterior chimney centre west, breezeway to garage rear. Text read, photos embedded in Text PDF.

## Match decision

Chosen GERS `b38552ea-3741-4600-bc91-8eb79f8857cc` v4, score 90.0, dist 0.0 m,
area 201.1 m², sources ['Microsoft ML Buildings']. point-in-footprint score90 area201.1, footprint includes breezeway/garage.
Anchor = footprint ring vertex-mean (-97.07646408, 36.11177492), never the NRHP point
(-97.07648699999999, 36.111822000000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.3×15.1 m block on footprint axes
   (u at -61.5°, front at +v bearing 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 3.4 m / total 7.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front; dormer/gable window on front; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 14000298 Cross, Hamilton, House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Hamilton Cross Farmhouse Colonial Revival, steeply pitched gambrel roof with continuous shed dormer (7 windows: 3 small centre, 2 larger each side), wood clapboard first floor, shingles dormer/second, symmetrical north facade central door under front-gable porch pediment on columns, paired 1/1 windows, exterior chimney centre west, breezeway to garage rear. Text read, photos embedded in Text PDF. Model: 1. Massing: footprint-rooted 25.3×15.1 m block on footprint axes (u at -61.5°, front at +v bearing 0°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 201.1 m², sources ['Microsoft ML Buildings']. point-in-footprint score90 area201.1, footprint includes breezeway/garage. Anchor = footprint ring vertex-mean (-97.07646408, 36.11177492), never the NRHP point (-97.07648699999999, 36.111822000000075). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Hamilton Cross Farmhouse Colonial Revival, steeply pitched gambrel roof with continuous shed dormer (7 windows: 3 small centre, 2 larger each side), wood clapboard first floor, shingles dormer/second, symmetrical north facade central door under front-gable porch pediment on columns, paired 1/1 windows, exterior Stage-5 fix components: porch_gable, service, dormer, pilaster (evidence-supported: porch_gable, service, dormer; unsupported/generic: pilaster); triangles 566->628, bbox [23.2, 7.6, 27.5]->[23.3, 7.6, 27.6] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
