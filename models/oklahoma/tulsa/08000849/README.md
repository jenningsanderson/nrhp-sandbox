---
nrhp_ref: 08000849
name: Tulsa Monument Company
state: oklahoma
county: tulsa
city: Tulsa
address: 1735 E. 11th St. S.
gers_id: 697a6bab-d498-49ea-964d-60c2fd57444f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held
lon: -95.96589809
lat: 36.14809579
eave_height_m: 5.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000849.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000849.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000849
sculpt: sculpt.py
anchor:
  lon: -95.96589809
  lat: 36.14809579
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ed702a08d4fd57c0abecbb22f8124240f38c2210d4fd57c013888d68f1124240fb308c05cffd57c09c0f7459f11242403df20703cffd57c0002bd1a3f312424066b098c7d0fd57c07da8d9a8f3124240a77114c5d0fd57c01176e50ef6124240a7125443d1fd57c03bf59210f6124240e8d3cf40d1fd57c06f302f1bf8124240ed702a08d4fd57c0abecbb22f8124240
  bbox:
  - -95.9660683
  - 36.1479904
  - -95.96576
  - 36.1481975
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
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

# 08000849 — Tulsa Monument Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1937 one-story Streamline Moderne monument company, smooth white plaster concrete, rectangular flat roof, central double glazed entry under flat ledge, secondary gray doors with stacked transoms, tall 12-pane metal windows, double-banded stringcourse, stepped center with clock tower (square black clocks), sign tables 'MONUMENT'/'MAUSOLEUMS' (lettering not modelled), gray banding. Text read; Photos PDF placeholder-sized.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `697a6bab-d498-49ea-964d-60c2fd57444f` v2, score 33.1, dist 6.9 m,
area 464 m², height 2.6350948810577393, candidate name 'Benchmark Monument',
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 6.9m'].
nearest 6.9m name Benchmark Monument (successor) 464m2; assumptive. identity_held.
Anchor = footprint ring vertex-mean (-95.96589809, 36.14809579), never the NRHP point
(-95.96581083999996, 36.14792800600003). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.7×22.7 m frame (u at -0.4°, front at +v, fill 0.74),
   roof form per nomination.
2. Openings/features: 7 front/back bays, 5 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 5.4 m / total 6.2 m from nomination stories/form and photo proportion
(Overture height 2.6350948810577393). Palette WALL [0.93, 0.91, 0.87, 1] / ROOF [0.4, 0.4, 0.4, 1] / ACCENT [0.35, 0.38, 0.4, 1], texture stucco.
Gaps/inference flagged: identity_held.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; sign/frieze band (lettering not modelled). Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 08000849 Tulsa Monument Company
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1937 one-story Streamline Moderne monument company, smooth white plaster concrete, rectangular flat roof, central double glazed entry under flat ledge, secondary gray doors with stacked transoms, tall 12-pane metal windows, double-banded stringcourse, stepped center with clock tower (square black clocks), sign tables 'MONUMENT'/'MAUSOLEUMS' (lettering not modelled), gray banding. Text read; Photos PDF placeholder-siz Model: 1. Massing: footprint-rooted 27.7×22.7 m frame (u at -0.4°, front at +v, fill 0.74), roof form per nomination. 2. Openings/features: 7 front/back bays, 5 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 33.1, dist 6.9 m, area 464 m², height 2.6350948810577393, candidate name 'Benchmark Monument', sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 6.9m']. nearest 6.9m name Benchmark Monument (successor) 464m2; assumptive. identity_held. Anchor = footprint ring vertex-mean (-9 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1937 one-story Streamline Moderne monument company, smooth white plaster concrete, rectangular flat roof, central double glazed entry under flat ledge, secondary gray doors with stacked transoms, tall 12-pane metal windows, double-banded stringcourse, stepped center with clock tower (square black clocks), sign tables Stage-5 fix components: tower, sign (evidence-supported: tower, sign; unsupported/generic: none); triangles 888->930, bbox [28.1, 9.7, 24.2]->[28.1, 9.7, 24.2] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
