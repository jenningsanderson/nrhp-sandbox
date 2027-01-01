---
nrhp_ref: '03000514'
name: Cushing American Legion Building
state: oklahoma
county: payne
city: Cushing
address: 212 S. Noble
gers_id: 7c80b8d4-5010-4c56-8fa5-c6e3c8f6988e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.76986652
lat: 35.9782924
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000514.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000514.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000514
sculpt: sculpt.py
anchor:
  lon: -96.76986652
  lat: 35.9782924
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000074c9649433158c0c6ccf40137fd4140ef09c84d433158c095980c6c3afd41405ef81cb3473158c01e20f35c3afd4140acda7fae473158c04f54dbf236fd4140074c9649433158c0c6ccf40137fd4140
  bbox:
  - -96.7700012
  - 35.9782394
  - -96.7697319
  - 35.9783454
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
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

# 03000514 — Cushing American Legion Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence

1924 Mission Revival one-story white stucco/clay-tile, 61x25ft main (38ft rear L), front-gable composition roof, shaped Mission parapets west and north, deep west portico on four square stucco posts with short towers above roof, flagpole, south elevation four sets of three large windows between pilasters, external chimney with dentil top. Photos 1-5 viewed.

## Match decision

Chosen GERS `7c80b8d4-5010-4c56-8fa5-c6e3c8f6988e` v4, score 90.0, dist 0.0 m,
area 278.4 m², sources ['Microsoft ML Buildings']. point-in-footprint score90, 24x12m fits 61ft+11ft portico x 38ft rear width.
Anchor = footprint ring vertex-mean (-96.76986652, 35.97829240), never the NRHP point
(-96.76986564299995, 35.978261032000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.2×11.5 m block on footprint axes
   (u at 0.5°, front at +v bearing 270°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 3.6 m / total 5.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; cornice/parapet cap band with dentil/bracket course. Addresses judge's largest discrepancy ("render: flat roof slab, sparse/detached windows; shaped Mission parapets, deep portico and short towers weak vs photos") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 03000514 Cushing American Legion Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat roof slab, sparse/detached windows; shaped Mission parapets, deep portico and short towers weak vs photos
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1924 Mission Revival one-story white stucco/clay-tile, 61x25ft main (38ft rear L), front-gable composition roof, shaped Mission parapets west and north, deep west portico on four square stucco posts with short towers above roof, flagpole, south elevation four sets of three large windows between pilasters, external chimney with dentil top. Photos 1-5 viewed. Model: 1. Massing: footprint-rooted 24.2×11.5 m block on footprint axes (u at 0.5°, front at +v bearing 270°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 278.4 m², sources ['Microsoft ML Buildings']. point-in-footprint score90, 24x12m fits 61ft+11ft portico x 38ft rear width. Anchor = footprint ring vertex-mean (-96.76986652, 35.97829240), never the NRHP point (-96.76986564299995, 35.978261032000034). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat roof slab, sparse/detached windows; shaped Mission parapets, deep portico and short towers weak vs photos
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1924 Mission Revival one-story white stucco/clay-tile, 61x25ft main (38ft rear L), front-gable composition roof, shaped Mission parapets west and north, deep west portico on four square stucco posts with short towers above roof, flagpole, south elevation four sets of three large windows between pilasters, external Stage-5 fix components: tower, porch_gable, parapet, cornice_dentil (evidence-supported: tower, porch_gable, parapet, cornice_dentil; unsupported/generic: none); triangles 492->748, bbox [24.8, 7.2, 13.7]->[24.8, 7.2, 14.2] m. Credit given only for: massing, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
