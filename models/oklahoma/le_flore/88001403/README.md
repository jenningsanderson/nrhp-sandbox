---
nrhp_ref: '88001403'
name: Poteau Community Building
state: oklahoma
county: le_flore
city: Poteau
address: Hill and Hopkins Sts.
gers_id: 4c540ec8-9613-4379-af27-720c4ef3ddf6
overture_version: 4
status: finished
held_reason: null
lon: -94.62347428
lat: 35.05373368
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001403.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001403.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001403
sculpt: sculpt.py
anchor:
  lon: -94.62347428
  lat: 35.05373368
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002a17cf45e8a757c0c96f7610e08641406635b808e7a757c088580e3ede864140ccecf318e5a757c087d6d4c3e186414090ce0a56e6a757c05cad1397e38641402a17cf45e8a757c0c96f7610e0864140
  bbox:
  - -94.6235518
  - 35.0536573
  - -94.623358
  - 35.0538205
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

# 88001403 — Poteau Community Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: 1936-37 two-story essentially rectangular 39x35ft rusticated/coursed native sandstone, intersecting gables/valleys composition shingles, exterior chimneys at either end of front portion, wood sash windows mostly in pairs between concrete sills/lintels, second-level entry by twin parallel steps forming inverted V, lower entry beneath, bottom floor into hillside.

## Match decision

Chosen GERS `4c540ec8-9613-4379-af27-720c4ef3ddf6` v4, score 90.0, dist 0.0 m,
area 148.2 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint area 148.2m2 extents 16.1x9.2m vs nomination 11.9x10.7m (rotated/diagonal footprint), margin 75.5.
Anchor = footprint ring vertex-mean (-94.62347428, 35.05373368), never the NRHP point
(-94.62349872499999, 35.053706946000034). Identity: identity ok.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.1×9.2 m block on footprint axes
   (u at -132.2°, front at -v), roof form per evidence (gable_u).
2. Openings/features: bay rhythm (4 front / 3 side bays,
   2 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture stone.
Heights eave 6.4 m / total 9.2 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

## Judge reviews

# Judge — 88001403 Poteau Community Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: 1936-37 two-story essentially rectangular 39x35ft rusticated/coursed native sandstone, intersecting gables/valleys composition shingles, exterior chimneys at either end of front portion, wood sash windows mostly in pairs between concrete sills/lintels, second-level entry by twin parallel steps forming inverted V, lower entry beneath, bottom floor into hillside. Model: 1. Massing: footprint-rooted 16.1×9.2 m block on footprint axes (u at -132.2°, front at -v), roof form per evidence (gable_u). 2. Openings/features: bay rhythm (4 front / 3 side bays, 2 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sc Match: score 90.0, dist 0.0 m, area 148.2 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint area 148.2m2 extents 16.1x9.2m vs nomination 11.9x10.7m (rotated/diagonal footprint), margin 75.5. Anchor = footprint ring vertex-mean (-94.62347428, 35.05373368), never the NRHP point (-94.6234987 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
