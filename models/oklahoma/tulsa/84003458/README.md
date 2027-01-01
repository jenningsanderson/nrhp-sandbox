---
nrhp_ref: '84003458'
name: Oklahoma Natural Gas Company Building
state: oklahoma
county: tulsa
city: Tulsa
address: 624 S. Boston Ave.
gers_id: 3d495184-7d8e-4403-8324-15733eaf76db
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: named candidate score 36.9 dist 20.6m area 630
  chosen over nearer Chamber of Commerce Building (different building); identity_held.
  Awaiting independent judge.'
lon: -95.9883644
lat: 36.14994363
eave_height_m: 36
total_height_m: 40
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003458.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003458.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003458
sculpt: sculpt.py
anchor:
  lon: -95.9883644
  lat: 36.14994363
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c3b414353dff57c00d31033a3813424060a8685144ff57c0cef7f82933134240490d124743ff57c0a6704e362f134240de9ed62343ff57c017e4784f2f134240a8e7381243ff57c095055d0c2f1342402b5327fb42ff57c01e311fb52e13424031e5e89642ff57c0ca8ee8f92e1342403777aa3242ff57c077ecb13e2f134240204ce54842ff57c02f826b932f1342406740626042ff57c0d0d556ec2f134240e7be41203cff57c0d97168363413424099ab30c73cff57c07f7c53a236134240c3b414353dff57c00d31033a38134240
  bbox:
  - -95.9885448
  - 36.1498629
  - -95.9880448
  - 36.1501534
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: named candidate score 36.9 dist 20.6m
    area 630 chosen over nearer Chamber of Commerce Building (different building);
    identity_held. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003458 — Oklahoma Natural Gas Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Oklahoma Natural Gas Co. Building: ten-story Art Deco tower, piers rising unbroken to top enhancing height, narrow vertical window strips, two-story first floor, stepped crown; photo facing SE with later low wing in front (not modelled).

## Match decision

Chosen GERS `3d495184-7d8e-4403-8324-15733eaf76db` v3, score 36.9, dist 20.6 m,
area 630.2 m², sources ['OpenStreetMap']. named candidate score 36.9 dist 20.6m area 630 chosen over nearer Chamber of Commerce Building (different building); identity_held.
Anchor = footprint ring vertex-mean (-95.98836440, 36.14994363), never the NRHP point [-95.98867474899998, 36.150152338000055].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-12.52,30.19] v[-4.68,12.1] m on footprint axes
   (u at 23.6°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 36 m / total 40 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("identity/footprint held: named candidate score 36.9 dist 20.6m area 630 chosen over nearer Chamber of Commerce Building (different building); identity_held.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003458 Oklahoma Natural Gas Company Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: named candidate score 36.9 dist 20.6m area 630 chosen over nearer Chamber of Commerce Building (different building); identity_held.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Oklahoma Natural Gas Co. Building: ten-story Art Deco tower, piers rising unbroken to top enhancing height, narrow vertical window strips, two-story first floor, stepped crown; photo facing SE with later low wing in front (not modelled). Model: 1. Massing: footprint-rooted rect u[-12.52,30.19] v[-4.68,12.1] m on footprint axes (u at 23.6°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 36.9, dist 20.6 m, area 630.2 m², sources ['OpenStreetMap']. named candidate score 36.9 dist 20.6m area 630 chosen over nearer Chamber of Commerce Building (different building); identity_held. Anchor = footprint ring vertex-mean (-95.98836440, 36.14994363), never the NRHP point [-95.9886747489 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: named candidate score 36.9 dist 20.6m area 630 chosen over nearer Chamber of Commerce Building (different building); identity_held.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Oklahoma Natural Gas Co. Building: ten-story Art Deco tower, piers rising unbroken to top enhancing height, narrow vertical window strips, two-story first floor, stepped crown; photo facing SE with later low wing in front (not Stage-5 fix components: fallback (evidence-supported: none; unsupported/generic: fallback); triangles 1544->1550, bbox [46.0, 40.5, 32.7]->[46.0, 40.5, 32.7] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (fallback) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
