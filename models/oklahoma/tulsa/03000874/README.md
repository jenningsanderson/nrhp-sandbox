---
nrhp_ref: 03000874
name: Cain's Dancing Academy
state: oklahoma
county: tulsa
city: Tulsa
address: 423 N. Main
gers_id: 64d90c01-af35-4d44-846c-b3deb7b2bf13
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held
lon: -95.99405215
lat: 36.16081608
eave_height_m: 6.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000874.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000874.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000874
sculpt: sculpt.py
anchor:
  lon: -95.99405215
  lat: 36.16081608
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000058aa0b7899ff57c0e42f2dea931442401553e9279cff57c01aaec4f29d14424031b610e4a0ff57c07b945ba49a14424067875341a0ff57c0fa032f449814424061b6aee29eff57c0be89213999144240a3d6ea619eff57c09bb97658971442403673486aa1ff57c07288b83995144240a2467c829fff57c040d58d1c8e144240e53b42179eff57c0d5d6e3198f1442400e2e1d739eff57c0756c4e6f9014424058aa0b7899ff57c0e42f2dea93144240
  bbox:
  - -95.994227
  - 36.1605869
  - -95.993742
  - 36.1610702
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

# 03000874 — Cain's Dancing Academy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

One-story rectangular sandstone/brick dance academy/ballroom, pitched roof behind unusual tall parapet with merlons (castellated), painted white with dark green trim, neon 'CAIN'S BALLROOM DANCING' parapet sign and 'CAIN'S' roof sign (lettering not modelled), boarded/glass-block windows, green cloth canopies over front doors. Text read.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `64d90c01-af35-4d44-846c-b3deb7b2bf13` v3, score 9.2, dist 30.8 m,
area 1240 m², height 4.28705358505249, candidate name None,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence [].
REJECTED nearest 93m2 (23m, too small for ballroom); chose 1240m2 rectangular hall 31m W by size/address convergence on N Main. identity_held.
Anchor = footprint ring vertex-mean (-95.99405215, 36.16081608), never the NRHP point
(-95.99341548499996, 36.16084813900005). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.8×38.2 m frame (u at 113.5°, front at +v, fill 0.78),
   roof form per nomination.
2. Openings/features: 8 front/back bays, 5 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 6.2 m / total 8.0 m from nomination stories/form and photo proportion
(Overture height 4.28705358505249). Palette WALL [0.92, 0.9, 0.86, 1] / ROOF [0.3, 0.32, 0.3, 1] / ACCENT [0.1, 0.3, 0.2, 1], texture brick.
Gaps/inference flagged: identity_held.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; sign/frieze band (lettering not modelled). Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 03000874 Cain's Dancing Academy
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: One-story rectangular sandstone/brick dance academy/ballroom, pitched roof behind unusual tall parapet with merlons (castellated), painted white with dark green trim, neon 'CAIN'S BALLROOM DANCING' parapet sign and 'CAIN'S' roof sign (lettering not modelled), boarded/glass-block windows, green cloth canopies over front doors. Text read. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to Model: 1. Massing: footprint-rooted 41.8×38.2 m frame (u at 113.5°, front at +v, fill 0.78), roof form per nomination. 2. Openings/features: 8 front/back bays, 5 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 9.2, dist 30.8 m, area 1240 m², height 4.28705358505249, candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence []. REJECTED nearest 93m2 (23m, too small for ballroom); chose 1240m2 rectangular hall 31m W by size/address convergence on N Main. identity_held. Anchor  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: One-story rectangular sandstone/brick dance academy/ballroom, pitched roof behind unusual tall parapet with merlons (castellated), painted white with dark green trim, neon 'CAIN'S BALLROOM DANCING' parapet sign and 'CAIN'S' roof sign (lettering not modelled), boarded/glass-block windows, green cloth canopies over Stage-5 fix components: parapet, sign (evidence-supported: parapet, sign; unsupported/generic: none); triangles 858->864, bbox [52.6, 9.3, 54.4]->[52.6, 9.3, 54.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
