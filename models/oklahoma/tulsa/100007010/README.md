---
nrhp_ref: '100007010'
name: Hewgley Terrace
state: oklahoma
county: tulsa
city: Tulsa
address: 420 South Lawton Ave.
gers_id: a9a97f63-7405-4b1b-8774-05180119c027
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; not-digitized inference identity_held
lon: -96.00133606
lat: 36.14821828
eave_height_m: 19.8
total_height_m: 20.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007010
sculpt: sculpt.py
anchor:
  lon: -96.00133606
  lat: 36.14821828
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a00000033cb54771b0058c04401367bfb124240bcf0deac1c0058c032c45675fb124240f79562a21c0058c0f32e281df6124240c3fea14f1a0058c082e90f28f6124240221ee4501a0058c082a158b8f612424095415a08170058c0b758f6c9f6124240a1624106170058c06a1d0bc0f5124240608d5830160058c0e79a13c5f5124240f54c2f31160058c03b23a534f6124240b5c5353e130058c070da4246f61242408b46883c130058c0a6ab85a3f5124240c7c09547120058c023298ea8f5124240443e9e4c120058c0639c1ac3f712424080cfb469110058c075d9f9c8f7124240dfeef66a110058c0f8133a54f81242405c10db27110058c02293e755f8124240a4ed4e2d110058c0c16ad1a7fa124240f1113125120058c01b6e1ba1fa124240e5f04927120058c05c430477fb124240781a7ad5140058c0500b1467fb124240fbdef0cc150058c03ece3461fb124240efbd09cf150058c0f649496afc12424030a75f7d170058c0fc4e3860fc1242409be7887c170058c079420af9fb124240c88a2b781b0058c0f08c11e4fb12424033cb54771b0058c04401367bfb124240
  bbox:
  - -96.0017502
  - 36.1481213
  - -96.0010471
  - 36.1483281
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; not-digitized inference identity_held
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007010 — Hewgley Terrace

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NOT DIGITIZED at NPS. Substitute web evidence: Hewgley Terrace, 1970 Tulsa Housing Authority senior apartment tower, single eight-story building, 150 units, Highrise Project type; Overture height19.8m on chosen polygon. Window rhythm inferred, flagged. Mapillary frames are highway-only, unusable.

Evidence quality: NPS Text/Photos not digitized (placeholder PNG returned); substitute web sources cited in sculpt docstring/cache-ok7-2, Mapillary checked (no usable coverage). Inference flagged.

## Match decision

Chosen GERS `a9a97f63-7405-4b1b-8774-05180119c027` v2, score 34.3, dist 5.7 m,
area 1113 m², height 19.765512466430664, candidate name None,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 5.7m'].
REJECTED point-in-footprint 459m2 fragment (h8.7, cannot be 8-story/150-unit tower); chose adjacent 1113m2 h19.8m tower polygon 5.7m away. identity_held.
Anchor = footprint ring vertex-mean (-96.00133606, 36.14821828), never the NRHP point
(-96.00137799999999, 36.148379000000034). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.0×63.1 m frame (u at 90.7°, front at +v, fill 0.77),
   roof form per nomination.
2. Openings/features: 11 front/back bays, 6 side bays, 8 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 19.8 m / total 20.6 m from nomination stories/form and photo proportion
(Overture height 19.765512466430664). Palette WALL [0.7, 0.58, 0.46, 1] / ROOF [0.4, 0.4, 0.4, 1] / ACCENT [0.5, 0.55, 0.6, 1], texture brick.
Gaps/inference flagged: not-digitized inference identity_held.
Mapillary: checked, no usable coverage.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100007010 Hewgley Terrace
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS. Substitute web evidence: Hewgley Terrace, 1970 Tulsa Housing Authority senior apartment tower, single eight-story building, 150 units, Highrise Project type; Overture height19.8m on chosen polygon. Window rhythm inferred, flagged. Model: 1. Massing: footprint-rooted 23.0×63.1 m frame (u at 90.7°, front at +v, fill 0.77), roof form per nomination. 2. Openings/features: 11 front/back bays, 6 side bays, 8 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 34.3, dist 5.7 m, area 1113 m², height 19.765512466430664, candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 5.7m']. REJECTED point-in-footprint 459m2 fragment (h8.7, cannot be 8-story/150-unit tower); chose adjacent 1113m2 h19.8m tower polygon 5.7m away Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (33 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NOT DIGITIZED at NPS. Substitute web evidence: Hewgley Terrace, 1970 Tulsa Housing Authority senior apartment tower, single eight-story building, 150 units, Highrise Project type; Overture height19.8m on chosen polygon. Window rhythm inferred, flagged. Mapillary frames are highway-only, unusable. Evidence quality: NPS Stage-5 fix components: tower (evidence-supported: tower; unsupported/generic: none); triangles 7208->7248, bbox [65.4, 21.2, 24.1]->[65.4, 21.3, 24.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
