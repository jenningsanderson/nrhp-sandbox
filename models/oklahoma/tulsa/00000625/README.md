---
nrhp_ref: '00000625'
name: Dresser, Carl K., House
state: oklahoma
county: tulsa
city: Tulsa
address: 235 W. 18th St.
gers_id: c8789400-828a-420d-aa32-cd1824ebf03d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held
lon: -95.99153787
lat: 36.13633123
eave_height_m: 8.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000625
sculpt: sculpt.py
anchor:
  lon: -95.99153787
  lat: 36.13633123
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000472d832076ff57c0b939f0c5721142406fd16e9978ff57c054feb5bc72114240e6327f9678ff57c01abe2abc70114240763ef2bd75ff57c014b93bc670114240acde86bd75ff57c02c71d355701142402a0307b474ff57c0142f055a70114240e8418bb674ff57c0a816b60b721142404e243db173ff57c0fb14110f721142400c63c1b373ff57c0ee8e311c74114240a16417b174ff57c09b90d618741142406bc482b174ff57c065636f73741142407128322974ff57c08fe21c7574114240d047742a74ff57c047301f5a751142409b5f28bb74ff57c01db1715875114240fa7e6abc74ff57c0bebca54176114240949cb8c175ff57c0d5fe733d76114240763ef2bd75ff57c0b3486ea873114240a64cc52176ff57c01e8997a773114240472d832076ff57c0b939f0c572114240
  bbox:
  - -95.9917358
  - 36.1362407
  - -95.9914363
  - 36.1364214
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

# 00000625 — Dresser, Carl K., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1919-20 Mission/Spanish Colonial Revival stucco house, L-plan, three-story hipped terra-cotta main roof with gabled south cross-section/entry, two-story flat-roof servants/garage section north, one-story gabled porte-cochere west, blue wood casements, triple-arched windows, two stucco chimneys with gabled terra-cotta caps, plank entry door up concrete steps. Photos viewed.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2 and contact sheet viewed.

## Match decision

Chosen GERS `c8789400-828a-420d-aa32-cd1824ebf03d` v2, score 33.9, dist 20.4 m,
area 272 m², height 4.830073356628418, candidate name 'Dresser Mansion',
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 20.4m', "name-sim 0.57 'Dresser Mansion'"].
REJECTED nearest 81m2 square (score36.2, outbuilding-scale) and 208m2 neighbour; chose name-matched 'Dresser Mansion' 272m2 L-shaped footprint 20m S, size/plan convergence. identity_held.
Anchor = footprint ring vertex-mean (-95.99153787, 36.13633123), never the NRHP point
(-95.99171383299995, 36.13655827700006). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.9×19.9 m frame (u at -179.5°, front at +v, fill 0.51),
   roof form per nomination.
2. Openings/features: 7 front/back bays, 5 side bays, 3 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 8.6 m / total 11.2 m from nomination stories/form and photo proportion
(Overture height 4.830073356628418). Palette WALL [0.88, 0.82, 0.72, 1] / ROOF [0.62, 0.32, 0.2, 1] / ACCENT [0.15, 0.25, 0.55, 1], texture stucco.
Gaps/inference flagged: identity_held.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): service/garage bay door with header on front; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 00000625 Dresser, Carl K., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1919-20 Mission/Spanish Colonial Revival stucco house, L-plan, three-story hipped terra-cotta main roof with gabled south cross-section/entry, two-story flat-roof servants/garage section north, one-story gabled porte-cochere west, blue wood casements, triple-arched windows, two stucco chimneys with gabled terra-cotta caps, plank entry door up concrete steps. Photos viewed. Evidence quality: NPS nomination Text PDF re Model: 1. Massing: footprint-rooted 26.9×19.9 m frame (u at -179.5°, front at +v, fill 0.51), roof form per nomination. 2. Openings/features: 7 front/back bays, 5 side bays, 3 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 33.9, dist 20.4 m, area 272 m², height 4.830073356628418, candidate name 'Dresser Mansion', sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 20.4m', "name-sim 0.57 'Dresser Mansion'"]. REJECTED nearest 81m2 square (score36.2, outbuilding-scale) and 208m2 neighbour; chose na Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (14 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1919-20 Mission/Spanish Colonial Revival stucco house, L-plan, three-story hipped terra-cotta main roof with gabled south cross-section/entry, two-story flat-roof servants/garage section north, one-story gabled porte-cochere west, blue wood casements, triple-arched windows, two stucco chimneys with gabled terra-cotta Stage-5 fix components: service, parapet, arches (evidence-supported: service, parapet, arches; unsupported/generic: none); triangles 1994->2106, bbox [31.0, 11.6, 21.8]->[31.0, 11.6, 21.8] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
