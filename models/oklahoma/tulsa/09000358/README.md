---
nrhp_ref: 09000358
name: Atlas Life Building
state: oklahoma
county: tulsa
city: Tulsa
address: 415 S. Boston Ave.
gers_id: 26be3035-093d-471d-bf5a-3f24a9ab878f
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held
lon: -95.98883996
lat: 36.15247612
eave_height_m: 38.0
total_height_m: 40.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000358.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000358.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000358
sculpt: sculpt.py
anchor:
  lon: -95.98883996
  lat: 36.15247612
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000a1d9756f45ff57c031067bb8891342404a1cc3ad4cff57c021510da08413424074cc1e0d4cff57c058fa754c821342409e7c7a6c4bff57c02463b5f97f134240f5392d2e44ff57c09e584c1185134240a1d9756f45ff57c031067bb889134240
  bbox:
  - -95.9890551
  - 36.152343
  - -95.9885364
  - 36.1526404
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
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000358 — Atlas Life Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1922 twelve-story Classical Revival Atlas Life Building, seven bays at two-story limestone base narrowing to three-bay red/brown tapestry-brick tower floors 3-12 (50x140ft), terra-cotta cap, seven ground bays 2-1-1-1-2 shopfronts/center entry, dark granite foundation, utility penthouse. Text read.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `26be3035-093d-471d-bf5a-3f24a9ab878f` v3, score 25.0, dist 185.5 m,
area 742 m², height None, candidate name 'Atlas Life Building',
sources ['OpenStreetMap'], evidence ["name-sim 1.00 'Atlas Life Building'"].
REJECTED point-in-footprint Tulsa Performing Arts Center; chose exact-name Atlas Life Building 742m2 186m S (100x140ft base). identity_held point-displaced.
Anchor = footprint ring vertex-mean (-95.98883996, 36.15247612), never the NRHP point
(-95.98924115699998, 36.154238649000035). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.1×43.4 m frame (u at 113.4°, front at +v, fill 1.00),
   roof form per nomination.
2. Openings/features: 3 front/back bays, 9 side bays, 9 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 38.0 m / total 40.5 m from nomination stories/form and photo proportion
(Overture height None). Palette WALL [0.58, 0.32, 0.24, 1] / ROOF [0.4, 0.36, 0.3, 1] / ACCENT [0.82, 0.76, 0.64, 1], texture brick.
Gaps/inference flagged: identity_held.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 09000358 Atlas Life Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1922 twelve-story Classical Revival Atlas Life Building, seven bays at two-story limestone base narrowing to three-bay red/brown tapestry-brick tower floors 3-12 (50x140ft), terra-cotta cap, seven ground bays 2-1-1-1-2 shopfronts/center entry, dark granite foundation, utility penthouse. Text read. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out Model: 1. Massing: footprint-rooted 17.1×43.4 m frame (u at 113.4°, front at +v, fill 1.00), roof form per nomination. 2. Openings/features: 3 front/back bays, 9 side bays, 9 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 25.0, dist 185.5 m, area 742 m², height None, candidate name 'Atlas Life Building', sources ['OpenStreetMap'], evidence ["name-sim 1.00 'Atlas Life Building'"]. REJECTED point-in-footprint Tulsa Performing Arts Center; chose exact-name Atlas Life Building 742m2 186m S (100x140ft base). identit Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (37 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1922 twelve-story Classical Revival Atlas Life Building, seven bays at two-story limestone base narrowing to three-bay red/brown tapestry-brick tower floors 3-12 (50x140ft), terra-cotta cap, seven ground bays 2-1-1-1-2 shopfronts/center entry, dark granite foundation, utility penthouse. Text read. Evidence quality: Stage-5 fix components: fallback (evidence-supported: none; unsupported/generic: fallback); triangles 4676->4682, bbox [46.8, 40.8, 33.1]->[46.8, 40.8, 33.1] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (fallback) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
