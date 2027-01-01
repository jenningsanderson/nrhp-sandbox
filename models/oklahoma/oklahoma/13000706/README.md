---
nrhp_ref: '13000706'
name: Wesley Hospital
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 300 NW 12th St.
gers_id: e041c35a-0202-47cf-91e1-77e83013869b
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 32.9, nearest footprint 7.1m, W-plan/size
  converge but footprint is merged/oversize (4180m2). Awaiting judge.'
lon: -97.51802933
lat: 35.48258259
eave_height_m: 11.5
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000706.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000706.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000706
sculpt: sculpt.py
anchor:
  lon: -97.51802933
  lat: 35.48258259
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000120000009093d3e81f6158c0d6f21483d1bd41405e1a7563306158c0a1979bb9d1bd41405e8da2bd306158c01fbc7669c3bd4140114f1b7a306158c0619797b2c2bd41400c5300312e6158c0619797b2c2bd4140182fccf82d6158c08ace8d44c3bd414066fa25e22d6158c030f31dfcc4bd4140a42ab7fe276158c05aceef45c5bd414076f7a523256158c08f577b33c5bd414076f7a523256158c0136ae10dc4bd414029b91ee0246158c0e932eb7bc3bd414082604491246158c0f6b292fbc2bd41409a18dc20246158c061c5a9d6c2bd4140077c7e18216158c0964e35c4c2bd4140aeeefdb2206158c0c029070ec3bd4140d2f58e64206158c0b4a95f8ec3bd4140011e0714206158c042ee7d05c4bd41409093d3e81f6158c0d6f21483d1bd4140
  bbox:
  - -97.5185999
  - 35.4825042
  - -97.5175726
  - 35.4829628
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held: score 32.9, nearest footprint 7.1m,
    W-plan/size converge but footprint is merged/oversize (4180m2). Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000706 — Wesley Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1911/1927/1931/1947 three-story red brick Classical Revival hospital, cast-stone trim, belt courses/cornices, medical medallions, W-shaped footprint of three wings + entrance block, faces north to NW 12th, basement raised at rear. Photos PDF not digitized; text only.

Cache: `cache-ok7-5/13000706-Text.pdf` + `13000706-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS e041c35a-0202-47cf-91e1-77e83013869b v2, score 32.9, dist 7.1m, area 4180m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 7.1m'], margin 17.4 over next candidate. identity_held: score 32.9, nearest footprint 7.1m, W-plan/size converge but footprint is merged/oversize (4180m2). Awaiting judge.
Anchor = footprint ring vertex-mean (-97.51802933, 35.48258259), never the NRHP point
(-97.51832065899998, 35.48302556800007). Model frame u at -0.5°, model 92.7×50.7 m
centred (-5.3, 16.3) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 11.5 m / total 12.2 m from nomination
stories/dimensions and photo proportion. Wall [0.55, 0.3, 0.24, 1], roof
[0.35, 0.34, 0.33, 1], accent [0.82, 0.78, 0.7, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: score 32.9, nearest footprint 7.1m, W-plan/size converge but footprint is merged/oversize (4180m2).") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 13000706 Wesley Hospital
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/2.5/3.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: identity/footprint held: score 32.9, nearest footprint 7.1m, W-plan/size converge but footprint is merged/oversize (4180m2).
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1911/1927/1931/1947 three-story red brick Classical Revival hospital, cast-stone trim, belt courses/cornices, medical medallions, W-shaped footprint of three wings + entrance block, faces north to NW 12th, basement raised at rear. Photos PDF not digitized; text only. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS e041c35a-0202-47cf-91e1-77e83013869b v2, score 32.9, dist 7.1m, area 4180m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 7.1m'], margin 17.4 over next candidate. identity_held: score 32.9, nearest footprint 7.1m, W-plan/size converge but footprint is merged/overs Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/2.5/4/3/2 = 2.80
Verdict: HELD
Largest discrepancy: identity/footprint held: score 32.9, nearest footprint 7.1m, W-plan/size converge but footprint is merged/oversize (4180m2).
footprintProblem: too-big
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1911/1927/1931/1947 three-story red brick Classical Revival hospital, cast-stone trim, belt courses/cornices, medical medallions, W-shaped footprint of three wings + entrance block, faces north to NW 12th, basement raised at rear. Photos PDF not digitized; text only. Cache: `cache-ok7-5/13000706-Text.pdf` + Stage-5 fix components: reveals (evidence-supported: reveals; unsupported/generic: none); triangles 2683->2689, bbox [93.3, 11.5, 52.4]->[93.3, 11.5, 52.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
