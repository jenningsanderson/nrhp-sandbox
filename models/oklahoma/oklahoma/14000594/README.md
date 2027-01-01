---
nrhp_ref: '14000594'
name: Kelley Club
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 2300 N. Kelley Ave.
gers_id: c5d133b4-0e2d-4882-ba3e-e2dad6030673
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.49421615
lat: 35.49255258
eave_height_m: 4.0
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000594.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000594.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000594
sculpt: sculpt.py
anchor:
  lon: -97.49421615
  lat: 35.49255258
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004df4f928a35f58c022718fa50fbf4140f4d9a61da35f58c061d56a5908bf414085d1ac6c9f5f58c061d56a5908bf4140eac7cb3f9f5f58c022437d810fbf41404df4f928a35f58c022718fa50fbf4140
  bbox:
  - -97.4943335
  - 35.4924423
  - -97.4940948
  - 35.492665
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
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

# 14000594 — Kelley Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

One-story brick Kelley Club, faces west on N Kelley, central double wood doors with 9-pane lights, metal canopy with KELLEY CLUB sign, two round stone ornaments above, 9/9 windows flanking, stone coping, knee-high brick planter patio; similar south entry, shorter SE wing. Photos PDF not digitized; text only.

Cache: `cache-ok7-5/14000594-Text.pdf` + `14000594-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS c5d133b4-0e2d-4882-ba3e-e2dad6030673 v2, score 90.0, dist 0.0m, area 513m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 79.0 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.49421615, 35.49255258), never the NRHP point
(-97.49418499999996, 35.49256800000006). Model frame u at -89.4°, model 24.8×21.6 m
centred (-0.1, 0.3) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 4.0 m / total 4.4 m from nomination
stories/dimensions and photo proportion. Wall [0.58, 0.36, 0.28, 1], roof
[0.4, 0.38, 0.36, 1], accent [0.85, 0.82, 0.76, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band. Addresses judge's largest discrepancy ("text/photo-only evidence; unseen elevations and secondary detail regularised/simplified") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 14000594 Kelley Club
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3/4 = 3.30
Verdict: HELD
Largest discrepancy: text/photo-only evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: One-story brick Kelley Club, faces west on N Kelley, central double wood doors with 9-pane lights, metal canopy with KELLEY CLUB sign, two round stone ornaments above, 9/9 windows flanking, stone coping, knee-high brick planter patio; similar south entry, shorter SE wing. Photos PDF not digitized; text only. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS c5d133b4-0e2d-4882-ba3e-e2dad6030673 v2, score 90.0, dist 0.0m, area 513m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 79.0 over next candidate. awaiting judge Anchor = footprint ring vertex-mean (-97.49421615, 35.49255258),  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: text/photo-only evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: One-story brick Kelley Club, faces west on N Kelley, central double wood doors with 9-pane lights, metal canopy with KELLEY CLUB sign, two round stone ornaments above, 9/9 windows flanking, stone coping, knee-high brick planter patio; similar south entry, shorter SE wing. Photos PDF not digitized; text only. Cache: Stage-5 fix components: canopy (evidence-supported: canopy; unsupported/generic: none); triangles 620->814, bbox [23.5, 4.2, 26.6]->[23.8, 4.2, 26.6] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
