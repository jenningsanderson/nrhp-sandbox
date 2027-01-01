---
nrhp_ref: '01001355'
name: Jones, Robert Lawton, House
state: oklahoma
county: tulsa
city: Tulsa
address: 1916 E. 47th St.
gers_id: 278855c2-ed25-4658-a07d-5ccbcd04002a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held
lon: -95.96338378
lat: 36.0949446
eave_height_m: 3.4
total_height_m: 3.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001355.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001355.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001355
sculpt: sculpt.py
anchor:
  lon: -95.96338378
  lat: 36.0949446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004430b374aafd57c0fd2a65be280c4240a96bed7daafd57c022b193b0250c424076afeeb3a5fd57c08ec3aa8b250c4240dbd31faba5fd57c0683d7c99280c42404430b374aafd57c0fd2a65be280c4240
  bbox:
  - -95.963531
  - 36.0948958
  - -95.9632366
  - 36.0949934
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001355 — Jones, Robert Lawton, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1959 Miesian International Style single-story flat-roof house, 2800sqft, exposed steel frame 8x24ft module, glass/wood walls, large roof overhangs, ventilation slot under metal roof, recessed south patio, limestone entry wall, separate carport 30ft away (not in footprint). Photos viewed.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2 and contact sheet viewed.

## Match decision

Chosen GERS `278855c2-ed25-4658-a07d-5ccbcd04002a` v2, score 21.1, dist 18.9 m,
area 271 m², height 4.917023181915283, candidate name None,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 18.9m'].
271m2 footprint = 2800sqft nomination area; REJECTED 428m2 southern neighbour. Nearest<=25m assumptive. identity_held.
Anchor = footprint ring vertex-mean (-95.96338378, 36.09494460), never the NRHP point
(-95.96336418699997, 36.094727007000074). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.3×10.3 m frame (u at 178.9°, front at +v, fill 1.00),
   roof form per nomination.
2. Openings/features: 6 front/back bays, 3 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 3.4 m / total 3.8 m from nomination stories/form and photo proportion
(Overture height 4.917023181915283). Palette WALL [0.55, 0.42, 0.3, 1] / ROOF [0.3, 0.3, 0.32, 1] / ACCENT [0.12, 0.18, 0.22, 1], texture wood.
Gaps/inference flagged: identity_held.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 01001355 Jones, Robert Lawton, House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1959 Miesian International Style single-story flat-roof house, 2800sqft, exposed steel frame 8x24ft module, glass/wood walls, large roof overhangs, ventilation slot under metal roof, recessed south patio, limestone entry wall, separate carport 30ft away (not in footprint). Photos viewed. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2 and contact sheet viewed. Model: 1. Massing: footprint-rooted 26.3×10.3 m frame (u at 178.9°, front at +v, fill 1.00), roof form per nomination. 2. Openings/features: 6 front/back bays, 3 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 21.1, dist 18.9 m, area 271 m², height 4.917023181915283, candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 18.9m']. 271m2 footprint = 2800sqft nomination area; REJECTED 428m2 southern neighbour. Nearest<=25m assumptive. identity_held. Anchor = footprint Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1959 Miesian International Style single-story flat-roof house, 2800sqft, exposed steel frame 8x24ft module, glass/wood walls, large roof overhangs, ventilation slot under metal roof, recessed south patio, limestone entry wall, separate carport 30ft away (not in footprint). Photos viewed. Evidence quality: NPS Stage-5 fix components: fallback (evidence-supported: none; unsupported/generic: fallback); triangles 886->892, bbox [28.3, 3.6, 14.2]->[28.3, 3.6, 14.2] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (fallback) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
