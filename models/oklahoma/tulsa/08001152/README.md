---
nrhp_ref: 08001152
name: Mayo Building
state: oklahoma
county: tulsa
city: Tulsa
address: 420 S. Main St.
gers_id: ff93662b-22bd-4baf-9a40-b622e62b8dd0
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held
lon: -95.9905657
lat: 36.15157171
eave_height_m: 32.0
total_height_m: 34.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001152
sculpt: sculpt.py
anchor:
  lon: -95.9905657
  lat: 36.15157171
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004e4f0e5567ff57c0cf15a58460134240e1c84d1e60ff57c0856ba45b65134240ce54884762ff57c09e7aa4c16d134240fa19cd8069ff57c0bea5f7e868134240b311e39068ff57c0d236fe44651342408b8dd4d663ff57c09ba102716813424044543c8963ff57c0e3f7db4367134240ad99c64068ff57c0af4cae18641342404e4f0e5567ff57c0cf15a58460134240
  bbox:
  - -95.9908144
  - 36.151383
  - -95.9902416
  - 36.151787
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08001152 — Mayo Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1910/1914/1917 Classical Revival office building 100x140ft, nine office floors over ground level, light brick east/south facades, granite ground floor, recessed main entry with flat aluminum marquee 'MAYO', storefronts both sides, flat tar/gravel roof with elevator penthouse. Text read.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `ff93662b-22bd-4baf-9a40-b622e62b8dd0` v3, score 25.0, dist 101.3 m,
area 1195 m², height 31.789400100708008, candidate name 'Mayo Building',
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ["name-sim 1.00 'Mayo Building'"].
REJECTED point-adjacent Palace/Tulsa World/Reunion polygons; chose exact-name Mayo Building 1195m2 (100x140ft=1301m2) 101m S, height31.8m. identity_held point-displaced.
Anchor = footprint ring vertex-mean (-95.99056570, 36.15157171), never the NRHP point
(-95.99078065999998, 36.15264106200004). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.7×43.0 m frame (u at -67.6°, front at +v, fill 0.90),
   roof form per nomination.
2. Openings/features: 7 front/back bays, 9 side bays, 9 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 32.0 m / total 34.0 m from nomination stories/form and photo proportion
(Overture height 31.789400100708008). Palette WALL [0.84, 0.78, 0.66, 1] / ROOF [0.35, 0.33, 0.3, 1] / ACCENT [0.4, 0.3, 0.22, 1], texture brick.
Gaps/inference flagged: identity_held.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; documented canopy/awning slab on brackets over entry with sign/frieze band. Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 08001152 Mayo Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1910/1914/1917 Classical Revival office building 100x140ft, nine office floors over ground level, light brick east/south facades, granite ground floor, recessed main entry with flat aluminum marquee 'MAYO', storefronts both sides, flat tar/gravel roof with elevator penthouse. Text read. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under paral Model: 1. Massing: footprint-rooted 30.7×43.0 m frame (u at -67.6°, front at +v, fill 0.90), roof form per nomination. 2. Openings/features: 7 front/back bays, 9 side bays, 9 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 25.0, dist 101.3 m, area 1195 m², height 31.789400100708008, candidate name 'Mayo Building', sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ["name-sim 1.00 'Mayo Building'"]. REJECTED point-adjacent Palace/Tulsa World/Reunion polygons; chose exact-name Mayo Building 1195m2 (100x Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (37 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1910/1914/1917 Classical Revival office building 100x140ft, nine office floors over ground level, light brick east/south facades, granite ground floor, recessed main entry with flat aluminum marquee 'MAYO', storefronts both sides, flat tar/gravel roof with elevator penthouse. Text read. Evidence quality: NPS Stage-5 fix components: storefront, canopy (evidence-supported: storefront, canopy; unsupported/generic: none); triangles 6232->6516, bbox [51.9, 34.6, 45.2]->[51.9, 34.6, 45.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
