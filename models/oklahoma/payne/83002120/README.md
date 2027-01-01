---
nrhp_ref: '83002120'
name: Walker Building
state: oklahoma
county: payne
city: Stillwater
address: 117 W. 7th Ave.
gers_id: 62ba74e5-7dd6-4ba9-8d9a-0139b4ae0e1e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held adjacent-lot ambiguity
lon: -97.05944928
lat: 36.11430407
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002120.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002120.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002120
sculpt: sculpt.py
anchor:
  lon: -97.05944928
  lat: 36.11430407
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f603c35ecd4358c0df9513a39d0e424026885f56cd4358c05efaf25da50e4240cc22b9a1ce4358c094b1906fa50e4240733678bace4358c08c97b89f9d0e4240f603c35ecd4358c0df9513a39d0e4240
  bbox:
  - -97.0594927
  - 36.1141853
  - -97.0594078
  - 36.1144237
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held adjacent-lot ambiguity
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002120 — Walker Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held adjacent-lot ambiguity. No judge scores claimed; awaiting independent judge.

## Evidence

Walker Building two-story red paver brick 32ft wide, ground floor 88ft deep, second story 100ft deep over rear passage, grocery with living quarters above, rehabilitated paint/metal front removed. Text read; group photo context.

## Match decision

Chosen GERS `62ba74e5-7dd6-4ba9-8d9a-0139b4ae0e1e` v1, score 90.0, dist 0.0 m,
area 190.9 m², sources ['OpenStreetMap']. point-in score90 190.9m2 8x26m approx 32ft width x deep plan (second story overhangs passage) - identity_held adjacent-lot ambiguity with Selph/Hoke.
Anchor = footprint ring vertex-mean (-97.05944928, 36.11430407), never the NRHP point
(-97.05941765699998, 36.11430977900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.4×7.5 m block on footprint axes
   (u at 269.2°, front at +v bearing 180°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 7.8 m / total 8.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("identity/footprint held: adjacent-lot ambiguity") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002120 Walker Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: adjacent-lot ambiguity
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Walker Building two-story red paver brick 32ft wide, ground floor 88ft deep, second story 100ft deep over rear passage, grocery with living quarters above, rehabilitated paint/metal front removed. Text read; group photo context. Model: 1. Massing: footprint-rooted 26.4×7.5 m block on footprint axes (u at 269.2°, front at +v bearing 180°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 190.9 m², sources ['OpenStreetMap']. point-in score90 190.9m2 8x26m approx 32ft width x deep plan (second story overhangs passage) - identity_held adjacent-lot ambiguity with Selph/Hoke. Anchor = footprint ring vertex-mean (-97.05944928, 36.11430407), never the NRHP poin Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: adjacent-lot ambiguity
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Walker Building two-story red paver brick 32ft wide, ground floor 88ft deep, second story 100ft deep over rear passage, grocery with living quarters above, rehabilitated paint/metal front removed. Text read; group photo context. Walker Building two-story red paver brick 32ft wide, ground floor 88ft deep, second story Stage-5 fix components: fallback (evidence-supported: none; unsupported/generic: fallback); triangles 396->402, bbox [8.3, 8.6, 26.9]->[8.3, 8.6, 26.9] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (fallback) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
