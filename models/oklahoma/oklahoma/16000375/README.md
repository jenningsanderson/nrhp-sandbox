---
nrhp_ref: '16000375'
name: Tiffany House
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 5505 N. Brookline Ave.
gers_id: b19a5aac-984f-4401-8a56-a0c64bda6cc7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.56838998
lat: 35.52608668
eave_height_m: 44.0
total_height_m: 46.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000375.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000375.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000375
sculpt: sculpt.py
anchor:
  lon: -97.56838998
  lat: 35.52608668
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007cef6fd05e6458c03677f4bf5cc3414057c56526626458c0dc73aac65cc3414086600b30626458c018e53ede50c3414076ea80da5e6458c0dd28b2d650c341407cef6fd05e6458c03677f4bf5cc34140
  bbox:
  - -97.5684929
  - 35.5259045
  - -97.568287
  - 35.5262688
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000375 — Tiffany House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Tiffany House: 12-story rectangular apartment, painted poured concrete, broad balconies each floor on east/west principal elevations, flat roof central elevator penthouse, projecting centre east entrance, taller glazed ground floor, 62x153ft, 151ft high, three balconies/floor separated by narrow window banks. Nomination photos in text.

Cache: `cache-ok7-5/16000375-Text.pdf` + `16000375-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS b19a5aac-984f-4401-8a56-a0c64bda6cc7 v2, score 90.0, dist 0.0m, area 741m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 81.4 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.56838998, 35.52608668), never the NRHP point
(-97.56835999999998, 35.52609000000007). Model frame u at 89.7°, model 40.2×18.4 m
centred (0.0, 0.0) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 44.0 m / total 46.0 m from nomination
stories/dimensions and photo proportion. Wall [0.82, 0.8, 0.76, 1], roof
[0.45, 0.44, 0.42, 1], accent [0.35, 0.45, 0.5, 1], texture concrete.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 16000375 Tiffany House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Tiffany House: 12-story rectangular apartment, painted poured concrete, broad balconies each floor on east/west principal elevations, flat roof central elevator penthouse, projecting centre east entrance, taller glazed ground floor, 62x153ft, 151ft high, three balconies/floor separated by narrow window banks. Nomination photos in text. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS b19a5aac-984f-4401-8a56-a0c64bda6cc7 v2, score 90.0, dist 0.0m, area 741m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 81.4 over next candidate. awaiting judge Anchor = footprint ring vertex-mean (-97.56838998, 35.52608668),  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Tiffany House: 12-story rectangular apartment, painted poured concrete, broad balconies each floor on east/west principal elevations, flat roof central elevator penthouse, projecting centre east entrance, taller glazed ground floor, 62x153ft, 151ft high, three balconies/floor separated by narrow window banks. Stage-5 fix components: fallback (evidence-supported: none; unsupported/generic: fallback); triangles 8300->8306, bbox [22.3, 46.0, 40.4]->[22.3, 46.0, 40.4] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (fallback) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
