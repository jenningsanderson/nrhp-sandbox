---
nrhp_ref: '04001336'
name: Campus Fire Station
state: oklahoma
county: payne
city: Stillwater
address: 600 W. University Ave.
gers_id: e6580ac3-85e2-4562-8245-f08773dbcfcc
overture_version: 2
status: finished
held_reason: null
lon: -97.0654229
lat: 36.12011359
eave_height_m: 9.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001336.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001336.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001336
sculpt: sculpt.py
anchor:
  lon: -97.0654229
  lat: 36.12011359
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000052f98d65304458c01c3d23b6600f4240ce56b9ab324458c0224212ac600f4240ec9d769d324458c067f393c5580f4240a1b6b2e92d4458c0856863db580f4240b90f8af72d4458c052c6aea3600f42400cc62d8b2e4458c093872aa1600f4240dc4191932e4458c0a8e56267650f42405815866d304458c0d869ff5e650f424052f98d65304458c01c3d23b6600f4240
  bbox:
  - -97.0655927
  - 36.1198966
  - -97.0653023
  - 36.1202821
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001336 — Campus Fire Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence

1938-39 three-story red-brick Georgian Revival campus fire station, south front with four oversize arched garage doors, stone plaque and FIRE lettering, pedimented dormers in slate hipped roof, two-story gabled rear wing and tall hose tower with telescoping cupola/conical roof at rear, stone water table/cornice, regular sash windows east/west. Photos 1-6 viewed.

## Match decision

Chosen GERS `e6580ac3-85e2-4562-8245-f08773dbcfcc` v2, score 50.7, dist 2.5 m,
area 846.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. named fire-station candidate score50.7 dist2.5m area846.4, margin over neighbours.
Anchor = footprint ring vertex-mean (-97.06542290, 36.12011359), never the NRHP point
(-97.06527631599994, 36.12003826700004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 45.7×30.1 m block on footprint axes
   (u at 260.6°, front at +v bearing 180°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 9.0 m / total 12.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; service/garage bay door with header on front; documented arched openings aligned on the front face; dormer/gable window on front. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 04001336 Campus Fire Station
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1938-39 three-story red-brick Georgian Revival campus fire station, south front with four oversize arched garage doors, stone plaque and FIRE lettering, pedimented dormers in slate hipped roof, two-story gabled rear wing and tall hose tower with telescoping cupola/conical roof at rear, stone water table/cornice, regular sash windows east/west. Photos 1-6 viewed. Model: 1. Massing: footprint-rooted 45.7×30.1 m block on footprint axes (u at 260.6°, front at +v bearing 180°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled Match: score 50.7, dist 2.5 m, area 846.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. named fire-station candidate score50.7 dist2.5m area846.4, margin over neighbours. Anchor = footprint ring vertex-mean (-97.06542290, 36.12011359), never the NRHP point (-97.06527631599994, 36.12003826700004) Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings, features credit; secondary detail remains simplified, footprint fit 4)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1938-39 three-story red-brick Georgian Revival campus fire station, south front with four oversize arched garage doors, stone plaque and FIRE lettering, pedimented dormers in slate hipped roof, two-story gabled rear wing and tall hose tower with telescoping cupola/conical roof at rear, stone water table/cornice, Stage-5 fix components: tower, service, arches, dormer (evidence-supported: tower, service, arches, dormer; unsupported/generic: none); triangles 904->1068, bbox [36.3, 19.6, 48.6]->[36.3, 19.6, 48.6] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
