---
nrhp_ref: '00000244'
name: United States Post Office and Courthouse
state: oklahoma
county: tulsa
city: Tulsa
address: 224 S. Boulder Ave.
gers_id: 0a324a65-b206-4e91-966a-470e0d63c73e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.99287987
lat: 36.15327783
eave_height_m: 13.0
total_height_m: 16.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000244
sculpt: sculpt.py
anchor:
  lon: -95.99287987
  lat: 36.15327783
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000009bfb500e8bff57c04ee6690aae1342409b6e7e688bff57c02f3d505daf1342405cf635dc91ff57c002f96de3aa13424076ba3d528eff57c0bb1b55979d1342406a12bc218dff57c03eb2b96a9e134240a6892df38cff57c050093ebc9d134240707033268eff57c0a4f32be79c134240c9bb348f8dff57c09f0e1ab09a1342402338e4558cff57c033e25d899b134240ad3830148bff57c0d7bdbacf961342405fdd674b8cff57c0d7a94df79513424065b7e0568bff57c03834c0609213424098254bf784ff57c0187f36cd961342407a3ab24d85ff57c0171dda1198134240a44632f584ff57c088be164f98134240b9fdf2c98aff57c0718e3a3aae1342409bfb500e8bff57c04ee6690aae134240
  bbox:
  - -95.9932776
  - 36.1529046
  - -95.9924901
  - 36.1537892
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000244 — United States Post Office and Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1915-17/1930-32 three-story Classical Revival limestone post office/courthouse, full basement, built-up asphalt mansard roof, 22 two-story Corinthian columns on facade supporting denticulated entablature, terra-cotta cornice, bronze-glass 1/1 windows, central/southern/northern glazed entries with bronze X grilles. Photos viewed.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2 and contact sheet viewed.

## Match decision

Chosen GERS `0a324a65-b206-4e91-966a-470e0d63c73e` v3, score 90.0, dist 0.0 m,
area 3450 m², height 16.31995391845703, candidate name 'Federal Building',
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint Federal Building; half-block footprint fits 160ft addition + original.
Anchor = footprint ring vertex-mean (-95.99287987, 36.15327783), never the NRHP point
(-95.99279805299994, 36.153383630000064). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 90.3×40.1 m frame (u at -66.6°, front at +v, fill 0.95),
   roof form per nomination.
2. Openings/features: 11 front/back bays, 7 side bays, 4 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 13.0 m / total 16.3 m from nomination stories/form and photo proportion
(Overture height 16.31995391845703). Palette WALL [0.82, 0.78, 0.68, 1] / ROOF [0.35, 0.33, 0.3, 1] / ACCENT [0.25, 0.2, 0.15, 1], texture stone.
Gaps/inference flagged: none beyond unseen elevations following documented rhythm.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 00000244 United States Post Office and Courthouse
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1915-17/1930-32 three-story Classical Revival limestone post office/courthouse, full basement, built-up asphalt mansard roof, 22 two-story Corinthian columns on facade supporting denticulated entablature, terra-cotta cornice, bronze-glass 1/1 windows, central/southern/northern glazed entries with bronze X grilles. Photos viewed. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-o Model: 1. Massing: footprint-rooted 90.3×40.1 m frame (u at -66.6°, front at +v, fill 0.95), roof form per nomination. 2. Openings/features: 11 front/back bays, 7 side bays, 4 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 90.0, dist 0.0 m, area 3450 m², height 16.31995391845703, candidate name 'Federal Building', sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint Federal Building; half-block footprint fits 160ft addition + original. Anchor = foo Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (17 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1915-17/1930-32 three-story Classical Revival limestone post office/courthouse, full basement, built-up asphalt mansard roof, 22 two-story Corinthian columns on facade supporting denticulated entablature, terra-cotta cornice, bronze-glass 1/1 windows, central/southern/northern glazed entries with bronze X grilles. Stage-5 fix components: pilaster, transom_sill, parapet (evidence-supported: none; unsupported/generic: pilaster, transom_sill, parapet); triangles 3488->3502, bbox [74.0, 16.3, 99.6]->[74.0, 16.3, 99.6] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
