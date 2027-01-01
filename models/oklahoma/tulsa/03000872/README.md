---
nrhp_ref: 03000872
name: Boulder-on-the-Park
state: oklahoma
county: tulsa
city: Tulsa
address: 1850 S. Boulder Ave.
gers_id: 143ce934-646b-4398-b242-504cd4ba6df4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held
lon: -95.9892089
lat: 36.13391805
eave_height_m: 10.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000872.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000872.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000872
sculpt: sculpt.py
anchor:
  lon: -95.9892089
  lat: 36.13391805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004fd65efa4dff57c0ea20544e201142403db088064eff57c09232f32e28114240725e526b50ff57c02df7b825281142408484285f50ff57c084e51945201142404fd65efa4dff57c0ea20544e20114240
  bbox:
  - -95.9892834
  - 36.1337973
  - -95.9891344
  - 36.1340388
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

# 03000872 — Boulder-on-the-Park

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Three-story brick flat-roof former Holland Hall school/office/KTUL radio, painted brick, paired/triple 6/1 wood windows, tall brick parapet with stone coping, stone beltcourse/water table, 1947 Moderne central glass-block shaft, blue ceramic tile, black structural-glass entry surround with flat metal canopy, NW brick chimney. Photos viewed.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2 and contact sheet viewed.

## Match decision

Chosen GERS `143ce934-646b-4398-b242-504cd4ba6df4` v2, score 33.0, dist 7.0 m,
area 349 m², height 6.719297409057617, candidate name None,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 7.0m'].
nearest 7.0m 349m2, 13.4x26.7m fits 3-story block; assumptive. identity_held.
Anchor = footprint ring vertex-mean (-95.98920890, 36.13391805), never the NRHP point
(-95.98905834099997, 36.13392107900006). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.6×13.1 m frame (u at -89.4°, front at +v, fill 1.00),
   roof form per nomination.
2. Openings/features: 5 front/back bays, 7 side bays, 3 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 10.2 m / total 11.0 m from nomination stories/form and photo proportion
(Overture height 6.719297409057617). Palette WALL [0.78, 0.72, 0.64, 1] / ROOF [0.35, 0.33, 0.3, 1] / ACCENT [0.15, 0.3, 0.45, 1], texture brick.
Gaps/inference flagged: identity_held.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 03000872 Boulder-on-the-Park
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Three-story brick flat-roof former Holland Hall school/office/KTUL radio, painted brick, paired/triple 6/1 wood windows, tall brick parapet with stone coping, stone beltcourse/water table, 1947 Moderne central glass-block shaft, blue ceramic tile, black structural-glass entry surround with flat metal canopy, NW brick chimney. Photos viewed. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetche Model: 1. Massing: footprint-rooted 26.6×13.1 m frame (u at -89.4°, front at +v, fill 1.00), roof form per nomination. 2. Openings/features: 5 front/back bays, 7 side bays, 3 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 33.0, dist 7.0 m, area 349 m², height 6.719297409057617, candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 7.0m']. nearest 7.0m 349m2, 13.4x26.7m fits 3-story block; assumptive. identity_held. Anchor = footprint ring vertex-mean (-95.98920890, 36.1339180 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Three-story brick flat-roof former Holland Hall school/office/KTUL radio, painted brick, paired/triple 6/1 wood windows, tall brick parapet with stone coping, stone beltcourse/water table, 1947 Moderne central glass-block shaft, blue ceramic tile, black structural-glass entry surround with flat metal canopy, NW brick Stage-5 fix components: canopy, parapet (evidence-supported: canopy, parapet; unsupported/generic: none); triangles 1792->2002, bbox [14.9, 12.4, 27.0]->[15.4, 12.4, 27.0] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
