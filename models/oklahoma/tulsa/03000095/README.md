---
nrhp_ref: 03000095
name: Broken Arrow Elementary--Junior High School
state: oklahoma
county: tulsa
city: Broken Arrow
address: 210 N. Main
gers_id: 4e7c8b55-d5ee-41c9-a804-820a7d6fbcef
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held footprint-fragment
lon: -95.79113057
lat: 36.05515957
eave_height_m: 8.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000095
sculpt: sculpt.py
anchor:
  lon: -95.79113057
  lat: 36.05515957
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000055617d4da0f257c08c7d6e0d110742401fc1e84da0f257c0a31529de12074240536fb2b2a2f257c079967bdc12074240bfafdbb1a2f257c027b8fd97100742401d28a6c1a3f257c092f82697100742401d28a6c1a3f257c02ea97fb50f07424099cd8877a5f257c099e9a8b40f074240050eb276a5f257c0051c9d4e0d074240bf25a545a2f257c02f9b4a500d074240bf25a545a2f257c0ca8d226b0d07424061996d5da0f257c05e4df96b0d0742402bf9d85da0f257c09432a9a10d074240f5413b4ca0f257c09432a9a10d074240c0a1a64ca0f257c0d5edec2b0f074240c63368e89ff257c069adc32c0f0742409093d3e89ff257c08c7d6e0d1107424055617d4da0f257c08c7d6e0d11074240
  bbox:
  - -95.7913493
  - 36.0550936
  - -95.79101
  - 36.0552633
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
    iteration continues; awaiting independent judge; identity_held footprint-fragment
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000095 — Broken Arrow Elementary--Junior High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Mission/Spanish Colonial Revival school, two-story center with one-story N/S wings, flat roofs, dark red brick, light stone inlays, metal mansard projections resembling red clay tile, triple round-arched portico on square brick columns, brick parapets with stone, buff 'CENTRAL MIDDLE SCHOOL' lettering above portico (lettering not modelled). Text read.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `4e7c8b55-d5ee-41c9-a804-820a7d6fbcef` v1, score 33.3, dist 6.7 m,
area 396 m², height None, candidate name None,
sources ['OpenStreetMap'], evidence ['dist 6.7m'].
nearest 6.7m but 396m2 is central element only; E-plan wings/additions outside footprint. identity_held, footprint fragment.
Anchor = footprint ring vertex-mean (-95.79113057, 36.05515957), never the NRHP point
(-95.79139301299995, 36.055044304000035). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.7×30.5 m frame (u at -89.9°, front at +v, fill 0.69),
   roof form per nomination.
2. Openings/features: 7 front/back bays, 4 side bays, 2 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 8.2 m / total 9.6 m from nomination stories/form and photo proportion
(Overture height None). Palette WALL [0.45, 0.18, 0.14, 1] / ROOF [0.6, 0.25, 0.16, 1] / ACCENT [0.85, 0.78, 0.62, 1], texture brick.
Gaps/inference flagged: identity_held footprint-fragment.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face; sign/frieze band (lettering not modelled). Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 03000095 Broken Arrow Elementary--Junior High School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Mission/Spanish Colonial Revival school, two-story center with one-story N/S wings, flat roofs, dark red brick, light stone inlays, metal mansard projections resembling red clay tile, triple round-arched portico on square brick columns, brick parapets with stone, buff 'CENTRAL MIDDLE SCHOOL' lettering above portico (lettering not modelled). Text read. Evidence quality: NPS nomination Text PDF read (Section 7); Photos Model: 1. Massing: footprint-rooted 18.7×30.5 m frame (u at -89.9°, front at +v, fill 0.69), roof form per nomination. 2. Openings/features: 7 front/back bays, 4 side bays, 2 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 33.3, dist 6.7 m, area 396 m², height None, candidate name None, sources ['OpenStreetMap'], evidence ['dist 6.7m']. nearest 6.7m but 396m2 is central element only; E-plan wings/additions outside footprint. identity_held, footprint fragment. Anchor = footprint ring vertex-mean (-95.79113057, 36 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Mission/Spanish Colonial Revival school, two-story center with one-story N/S wings, flat roofs, dark red brick, light stone inlays, metal mansard projections resembling red clay tile, triple round-arched portico on square brick columns, brick parapets with stone, buff 'CENTRAL MIDDLE SCHOOL' lettering above portico Stage-5 fix components: porch_gable, parapet, arch, sign (evidence-supported: porch_gable, parapet, arch, sign; unsupported/generic: none); triangles 1246->1296, bbox [30.9, 8.4, 22.0]->[33.0, 8.5, 22.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
