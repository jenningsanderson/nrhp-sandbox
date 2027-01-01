---
nrhp_ref: '16000624'
name: Blue Cross Blue Shield of Oklahoma Building
state: oklahoma
county: tulsa
city: Tulsa
address: 1215 S. Boulder Ave.
gers_id: 5ea7e5b5-5b68-4b1f-8de1-4f97fc44b723
overture_version: 2
status: finished
held_reason: null
lon: -95.98805839
lat: 36.1442884
eave_height_m: 38
total_height_m: 39
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000624.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000624.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000624
sculpt: sculpt.py
anchor:
  lon: -95.98805839
  lat: 36.1442884
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000034b275ba3dff57c0bb1a8f087c124240ebc891ce40ff57c0141ed9017c124240a9f00cbf40ff57c06c6e96dc72124240e26366553aff57c0c571e0d572124240e29414b339ff57c0ddf52dce73124240a7ef90bd39ff57c02881cd397812424065b84b2c3aff57c0fe01203878124240ee563b2f3aff57c06203d8367b1242409ff29eb93dff57c0fdc79d2d7b12424034b275ba3dff57c0bb1a8f087c124240
  bbox:
  - -95.9883305
  - 36.1441295
  - -95.9878967
  - 36.1444102
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.0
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

# 16000624 — Blue Cross Blue Shield of Oklahoma Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

12-story+basement Modern Movement, muted yellow-tan brick, flat roof, 99x118ft rectangular plan stepping in 9ft on north, continuous fixed window bands + projecting concrete canopies west/south, rectangular fixed panes east/north, glass-door entrance under concrete canopy with bas-relief + BCBS emblems (lettering/relief not modelled), pink marble planter. Photos PDF not digitized (PNG placeholder) - text-only.

## Match decision

Chosen GERS `5ea7e5b5-5b68-4b1f-8de1-4f97fc44b723` v2, score 90.0, dist 0.0 m,
area 1106.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 1106, Overture name Univ. of Tulsa Oxley College = reuse of same building; 99x118ft=30x36m matches footprint bbox. Far BCBS-named candidates rejected (newer campus).
Anchor = footprint ring vertex-mean (-95.98805839, 36.14428840), never the NRHP point [-95.98813199999995, 36.14424500000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-24.49,14.57] v[-17.54,13.44] m on footprint axes
   (u at -0.1°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 38 m / total 39 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band. Addresses judge's largest discrepancy ("documented canopy absent/weak in sculpt.py") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 16000624 Blue Cross Blue Shield of Oklahoma Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: documented canopy absent/weak in sculpt.py
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 12-story+basement Modern Movement, muted yellow-tan brick, flat roof, 99x118ft rectangular plan stepping in 9ft on north, continuous fixed window bands + projecting concrete canopies west/south, rectangular fixed panes east/north, glass-door entrance under concrete canopy with bas-relief + BCBS emblems (lettering/relief not modelled), pink marble planter. Photos PDF not digitized (PNG placeholder) - text-only. Model: 1. Massing: footprint-rooted rect u[-24.49,14.57] v[-17.54,13.44] m on footprint axes (u at -0.1°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 1106.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 1106, Overture name Univ. of Tulsa Oxley College = reuse of same building; 99x118ft=30x36m matches footprint bbox. Far BCBS-named candidates rejected (newer campus). Anchor = Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (17 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: residual: documented canopy absent/weak in sculpt.py (mitigated by stage-5 massing, features credit; secondary detail remains simplified, footprint fit 4)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 12-story+basement Modern Movement, muted yellow-tan brick, flat roof, 99x118ft rectangular plan stepping in 9ft on north, continuous fixed window bands + projecting concrete canopies west/south, rectangular fixed panes east/north, glass-door entrance under concrete canopy with bas-relief + BCBS emblems Stage-5 fix components: canopy (evidence-supported: canopy; unsupported/generic: none); triangles 5488->5790, bbox [39.3, 38.6, 33.3]->[39.3, 38.6, 33.3] m. Credit given only for: massing, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
