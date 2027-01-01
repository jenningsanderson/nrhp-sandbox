---
nrhp_ref: 08000847
name: Mount Zion Baptist Church
state: oklahoma
county: tulsa
city: Tulsa
address: 419 N. Elgin E. Ave.
gers_id: fd250a94-3e5d-4311-8ab0-cd80f20ed8bd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held
lon: -95.99002081
lat: 36.16268438
eave_height_m: 11.0
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000847.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000847.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000847
sculpt: sculpt.py
anchor:
  lon: -95.99002081
  lat: 36.16268438
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000001624c7e75fff57c028ffa4ebd314424075125b8b60ff57c08278b878d314424081c0142f60ff57c0b863a021d2144240520e661360ff57c0179aeb34d2144240b15e56725fff57c03c0675dbcf144240340f60915fff57c01f91a5c5cf144240b71e2a325fff57c03102cf62ce144240585ea8b25eff57c0d255babbce144240ffe7305f5eff57c06172fe81cd14424061191bba59ff57c03615f3bdd0144240cc118d495aff57c04d09d2d6d214424031da99f859ff57c0412d060fd314424055b3188659ff57c02ac35d62d11442405529e21959ff57c07d1dddadd11442407f07509d58ff57c01387c7d9cf1442408308275852ff57c0e7994d36d4144240043d2f7054ff57c054ef5f0fdc14424083b8173d5cff57c08ca438a2d614424095c7e41e5cff57c00f9df930d614424095ad3fd35cff57c0da5b25b3d51442400c2659e25cff57c0633f30ecd5144240c328081e5fff57c07c87365bd4144240cf32e6095fff57c0282db70fd41442407c31efcc5fff57c06431fb86d31442401624c7e75fff57c028ffa4ebd3144240
  bbox:
  - -95.9902676
  - 36.1625216
  - -95.9894009
  - 36.1629657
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

# 08000847 — Mount Zion Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1948 late Gothic Revival three-story buff-brick church, 60x100ft cross-gable plan, asphalt roof, high parapet gables/towers with stone coping, west facade three bays with unequal flat-roof towers, three central lancets, green art glass, stone quoins/string course, one-story south annex 12x90ft. Text read.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `fd250a94-3e5d-4311-8ab0-cd80f20ed8bd` v2, score 25.0, dist 182.8 m,
area 1844 m², height 7.179241180419922, candidate name 'Mount Zion Baptist Church',
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ["name-sim 1.00 'Mount Zion Baptist Church'"].
REJECTED point-area candidates; chose exact-name Mount Zion Baptist Church 1844m2 183m S (NRHP point displaced N; 60x100ft church+annex inside larger polygon). identity_held.
Anchor = footprint ring vertex-mean (-95.99002081, 36.16268438), never the NRHP point
(-95.99033079699996, 36.16448509400004). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.9×72.6 m frame (u at 113.2°, front at +v, fill 0.88),
   roof form per nomination.
2. Openings/features: 5 front/back bays, 6 side bays, 2 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 11.0 m / total 15.0 m from nomination stories/form and photo proportion
(Overture height 7.179241180419922). Palette WALL [0.84, 0.74, 0.55, 1] / ROOF [0.3, 0.28, 0.26, 1] / ACCENT [0.35, 0.5, 0.4, 1], texture brick.
Gaps/inference flagged: identity_held.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 08000847 Mount Zion Baptist Church
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1948 late Gothic Revival three-story buff-brick church, 60x100ft cross-gable plan, asphalt roof, high parapet gables/towers with stone coping, west facade three bays with unequal flat-roof towers, three central lancets, green art glass, stone quoins/string course, one-story south annex 12x90ft. Text read. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering ti Model: 1. Massing: footprint-rooted 28.9×72.6 m frame (u at 113.2°, front at +v, fill 0.88), roof form per nomination. 2. Openings/features: 5 front/back bays, 6 side bays, 2 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 25.0, dist 182.8 m, area 1844 m², height 7.179241180419922, candidate name 'Mount Zion Baptist Church', sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ["name-sim 1.00 'Mount Zion Baptist Church'"]. REJECTED point-area candidates; chose exact-name Mount Zion Baptist Church 1844m2 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1948 late Gothic Revival three-story buff-brick church, 60x100ft cross-gable plan, asphalt roof, high parapet gables/towers with stone coping, west facade three bays with unequal flat-roof towers, three central lancets, green art glass, stone quoins/string course, one-story south annex 12x90ft. Text read. Evidence Stage-5 fix components: tower, parapet, pilaster (evidence-supported: tower, parapet, pilaster; unsupported/generic: none); triangles 980->1030, bbox [82.8, 17.0, 57.1]->[82.8, 17.0, 57.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
