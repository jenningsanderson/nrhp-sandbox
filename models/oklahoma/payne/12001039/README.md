---
nrhp_ref: '12001039'
name: Gillespie Drilling Company Building
state: oklahoma
county: payne
city: Cushing
address: 317 W. Broadway
gers_id: cd232e05-9173-42d9-859b-a5a9b5bc375c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.77588483
lat: 35.9813008
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001039.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001039.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001039
sculpt: sculpt.py
anchor:
  lon: -96.77588483
  lat: 35.9813008
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000058f50368a53158c035d4282499fd41403a973d64a53158c066b56565a0fd4140141f44d7aa3158c00db21b6ca0fd4140fcdc75dbaa3158c0e8c64f3e98fd41405d644c0ba83158c094c8f43a98fd41409204e10aa83158c088d2832799fd414058f50368a53158c035d4282499fd4140
  bbox:
  - -96.7760533
  - 35.9812082
  - -96.7757197
  - 35.9814582
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12001039 — Gillespie Drilling Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; text-led, photos embedded in text. No judge scores claimed; awaiting independent judge.

## Evidence

Organic polygonal Gillespie Drilling Co. building, folded-plate metal roof wide overhangs, conical teepee-like structure/skylight rising through centre, clerestory windows mimicking roof shape, vertical wood board walls, NW entry with floor-to-ceiling sidelight, sliding glass door NE, matching folded-plate carport west to street, oil-pipe downspouts/ornament. Text read; Photos PDF not digitized, photos embedded in Text PDF - text-led.

## Match decision

Chosen GERS `cd232e05-9173-42d9-859b-a5a9b5bc375c` v4, score 37.3, dist 2.7 m,
area 781.4 m², sources ['Microsoft ML Buildings']. score37.3 dist2.7m area781.4 polygonal footprint, margin 16.7.
Anchor = footprint ring vertex-mean (-96.77588483, 35.98130080), never the NRHP point
(-96.77604881399998, 35.98148266800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.3×38.7 m block on footprint axes
   (u at 50.4°, front at +v bearing 315°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 3.4 m / total 6.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): ribbon/clerestory glazing band across front. Addresses judge's largest discrepancy ("text-led evidence; unseen elevations and secondary detail regularised/simplified") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 12001039 Gillespie Drilling Company Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: text-led evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Organic polygonal Gillespie Drilling Co. building, folded-plate metal roof wide overhangs, conical teepee-like structure/skylight rising through centre, clerestory windows mimicking roof shape, vertical wood board walls, NW entry with floor-to-ceiling sidelight, sliding glass door NE, matching folded-plate carport west to street, oil-pipe downspouts/ornament. Text read; Photos PDF not digitized, photos embedded in Te Model: 1. Massing: footprint-rooted 40.3×38.7 m block on footprint axes (u at 50.4°, front at +v bearing 315°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 37.3, dist 2.7 m, area 781.4 m², sources ['Microsoft ML Buildings']. score37.3 dist2.7m area781.4 polygonal footprint, margin 16.7. Anchor = footprint ring vertex-mean (-96.77588483, 35.98130080), never the NRHP point (-96.77604881399998, 35.98148266800007). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3.5/4/3/3.5 = 3.40
Verdict: HELD
Largest discrepancy: text-led evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Organic polygonal Gillespie Drilling Co. building, folded-plate metal roof wide overhangs, conical teepee-like structure/skylight rising through centre, clerestory windows mimicking roof shape, vertical wood board walls, NW entry with floor-to-ceiling sidelight, sliding glass door NE, matching folded-plate carport Stage-5 fix components: ribbon (evidence-supported: ribbon; unsupported/generic: none); triangles 702->722, bbox [64.6, 6.9, 56.4]->[64.6, 6.9, 56.4] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
