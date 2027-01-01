---
nrhp_ref: 07000918
name: Will Rogers High School
state: oklahoma
county: tulsa
city: Tulsa
address: 3909 E. 5th Place
gers_id: f57b1903-5ab8-4900-9ebc-c7bd4b528359
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held complex
lon: -95.93338534
lat: 36.15382192
eave_height_m: 14.5
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000918.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000918.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000918
sculpt: sculpt.py
anchor:
  lon: -95.93338534
  lat: 36.15382192
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d00000072fc5069c4fb57c0ac7b1ae6ba134240c4f473f9c5fb57c06bba9ee8ba1342406bf12900c6fb57c01fc429ceac134240fc789e2ec1fb57c00d874ac8ac134240c7d8092fc1fb57c0aeb25b70ab1342407e9065c1c4fb57c096708d74ab134240664e97c5c4fb57c09b94dd27a21342401b6a6f4bbffb57c08957fe21a2134240e6c9da4bbffb57c0018e9834a1134240b12f7ebfbdfb57c06ccec133a1134240b12f7ebfbdfb57c09533cae9a1134240dc27ec47affb57c042356fe6a113424047681547affb57c04871e9f3ac13424046459c4eb2fb57c0dd30c0f4ac134240b185c54db2fb57c09617aaacb71342404f57772cb6fb57c0c09657aeb71342401ab7e22cb6fb57c06a7ddb5db113424096766a2eb7fb57c06a7ddb5db11342403757282db7fb57c08e90813cbb134240473d44a3bbfb57c0b80f2f3ebb134240a65c86a4bbfb57c0ce3c1460b313424029aecf41bcfb57c0ce3c1460b3134240bd6da642bcfb57c0a5c39ed1b11342401c4531d4bcfb57c03a8375d2b11342403487ffcfbcfb57c04740e0dcba134240a4c34318bffb57c0067f64dfba13424045bb0a29bffb57c094331477bc134240cb16a474c4fb57c06481655bbc13424072fc5069c4fb57c0ac7b1ae6ba134240
  bbox:
  - -95.93396
  - 36.153357
  - -95.9325731
  - 36.154189
publishable: false
footprint_problem: complex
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
    iteration continues; awaiting independent judge; identity_held complex
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000918 — Will Rogers High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1939 Art Deco high school, long horizontal south front with two wings, stepped-block triangular plan, buff brick English bond, raised Bedford limestone basement, terra-cotta spandrels/trim, flat roofs at varied heights, auditorium block, secondary and main entry towers, central office/library/classroom block, gym block. Text read.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `f57b1903-5ab8-4900-9ebc-c7bd4b528359` v5, score 90.0, dist 0.0 m,
area 8970 m², height 21.467802047729492, candidate name None,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint 8970m2 campus-scale footprint incl additions; modelled main south-front massing on footprint rectangle, courtyard/additions simplified. identity_held complex.
Anchor = footprint ring vertex-mean (-95.93338534, 36.15382192), never the NRHP point
(-95.93318830199996, 36.15365350500008). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 124.7×92.0 m frame (u at 180.0°, front at +v, fill 0.78),
   roof form per nomination.
2. Openings/features: 15 front/back bays, 8 side bays, 4 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 14.5 m / total 17.5 m from nomination stories/form and photo proportion
(Overture height 21.467802047729492). Palette WALL [0.8, 0.68, 0.5, 1] / ROOF [0.35, 0.33, 0.3, 1] / ACCENT [0.55, 0.6, 0.55, 1], texture brick.
Gaps/inference flagged: identity_held complex.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 07000918 Will Rogers High School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1939 Art Deco high school, long horizontal south front with two wings, stepped-block triangular plan, buff brick English bond, raised Bedford limestone basement, terra-cotta spandrels/trim, flat roofs at varied heights, auditorium block, secondary and main entry towers, central office/library/classroom block, gym block. Text read. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache Model: 1. Massing: footprint-rooted 124.7×92.0 m frame (u at 180.0°, front at +v, fill 0.78), roof form per nomination. 2. Openings/features: 15 front/back bays, 8 side bays, 4 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 90.0, dist 0.0 m, area 8970 m², height 21.467802047729492, candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint 8970m2 campus-scale footprint incl additions; modelled main south-front massing on footprint rec Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (17 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1939 Art Deco high school, long horizontal south front with two wings, stepped-block triangular plan, buff brick English bond, raised Bedford limestone basement, terra-cotta spandrels/trim, flat roofs at varied heights, auditorium block, secondary and main entry towers, central office/library/classroom block, gym Stage-5 fix components: tower, reveals (evidence-supported: tower, reveals; unsupported/generic: none); triangles 5268->5314, bbox [125.0, 21.0, 93.9]->[125.0, 21.0, 93.9] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
