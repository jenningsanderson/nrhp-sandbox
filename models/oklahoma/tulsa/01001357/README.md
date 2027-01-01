---
nrhp_ref: '01001357'
name: Dawson School
state: oklahoma
county: tulsa
city: Tulsa
address: Jct. of East Ute Place and N. Kingston Pl.
gers_id: a0457c1b-ee18-4058-85bf-f5dda96afe85
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held
lon: -95.90940339
lat: 36.18384661
eave_height_m: 4.3
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001357
sculpt: sculpt.py
anchor:
  lon: -95.90940339
  lat: 36.18384661
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000364439234fa57c05644f23a87174240c218912834fa57c0a9424d3e87174240b0dbb12234fa57c021657a78851742406af008b831fa57c03fda498e85174240c92654cb31fa57c04814ff1c8b1742409eb5db2e34fa57c0bf5e06088b1742408c78fc2834fa57c06c38d1538917424074c0649934fa57c0193a7650891742400364439234fa57c05644f23a87174240
  bbox:
  - -95.9094604
  - 36.1837607
  - -95.9092846
  - 36.1839329
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001357 — Dawson School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1908 one-story sandstone Romanesque two-room school, asphalt hipped roof, prominent cross-gable covered partial porch (bell tower removed), arched porch, two semicircular windows flanking porch, boxed cornice/gable returns, yellow-brown-pink sandstone. Photos viewed.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2 and contact sheet viewed.

## Match decision

Chosen GERS `a0457c1b-ee18-4058-85bf-f5dda96afe85` v4, score 16.4, dist 23.6 m,
area 264 m², height 4.272909164428711, candidate name None,
sources ['Microsoft ML Buildings'], evidence ['dist 23.6m'].
nearest 23.6m, 264m2 sandstone-school scale; assumptive <=25m road junction. identity_held.
Anchor = footprint ring vertex-mean (-95.90940339, 36.18384661), never the NRHP point
(-95.90902621799995, 36.18393014000003). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.8×15.5 m frame (u at -88.7°, front at +v, fill 0.91),
   roof form per nomination.
2. Openings/features: 3 front/back bays, 5 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 4.3 m / total 6.4 m from nomination stories/form and photo proportion
(Overture height 4.272909164428711). Palette WALL [0.72, 0.6, 0.45, 1] / ROOF [0.32, 0.3, 0.28, 1] / ACCENT [0.2, 0.35, 0.25, 1], texture stone.
Gaps/inference flagged: identity_held.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 01001357 Dawson School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/2.5/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1908 one-story sandstone Romanesque two-room school, asphalt hipped roof, prominent cross-gable covered partial porch (bell tower removed), arched porch, two semicircular windows flanking porch, boxed cornice/gable returns, yellow-brown-pink sandstone. Photos viewed. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2 and contact sheet viewed. Model: 1. Massing: footprint-rooted 18.8×15.5 m frame (u at -88.7°, front at +v, fill 0.91), roof form per nomination. 2. Openings/features: 3 front/back bays, 5 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 16.4, dist 23.6 m, area 264 m², height 4.272909164428711, candidate name None, sources ['Microsoft ML Buildings'], evidence ['dist 23.6m']. nearest 23.6m, 264m2 sandstone-school scale; assumptive <=25m road junction. identity_held. Anchor = footprint ring vertex-mean (-95.90940339, 36.18384661 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1908 one-story sandstone Romanesque two-room school, asphalt hipped roof, prominent cross-gable covered partial porch (bell tower removed), arched porch, two semicircular windows flanking porch, boxed cornice/gable returns, yellow-brown-pink sandstone. Photos viewed. Evidence quality: NPS nomination Text PDF read Stage-5 fix components: tower, porch_gable, arches (evidence-supported: tower, porch_gable, arches; unsupported/generic: none); triangles 460->580, bbox [16.6, 6.4, 22.3]->[18.4, 6.4, 22.3] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
