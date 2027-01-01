---
nrhp_ref: '72001289'
name: Jackson's Mill
state: west-virginia
county: lewis
city: Jackson Mill
address: E of Jackson Mill on Rte. 1
gers_id: e215a9c2-790f-4059-a185-ce45bb5a76e2
overture_version: 3
status: finished
held_reason: null
lon: -80.46617595
lat: 39.0963089
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001289
anchor:
  lon: -80.46617595
  lat: 39.0963089
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bd00fbe8d41d54c0b07db72f568c4340c1131f44d71d54c0639ef06d558c434086b652bed61d54c0a1528083518c434081a32e63d41d54c0ee314745528c4340bd00fbe8d41d54c0b07db72f568c4340
  bbox:
  - -80.4662638
  - 39.0962376
  - -80.4660881
  - 39.0963802
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72001289 — Jackson's Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Jackson's Mill 1837, three-story weatherboarded frame mill 40 ft long by 36 ft 8 in wide, stone foundation open at river end, hand-cut shingle roof stained green, 20 double-sash multi-pane windows, third floor gabled with front hoist doorway and pulley, museum entrance first floor. Photo: white 3-story mill, gable front, regular small windows, stone basement.


## Match decision

Name-sim 0.76 dist 13.6 m score 45.3, 171.1 m2 13.5x12.7 m vs nomination 12.2x11.2 m; accepted on name convergence.
Anchor = footprint ring vertex-mean (-80.46617595, 39.0963089),
never the NRHP point [-80.46626195299996, 39.09611800400006]. Footprint 171.1 m2,
dist 13.6 m, score 45.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Jackson's Mill (Historic). Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 11.2 m from nomination
description + photo proportion; Overture height 6.061105251312256 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Judge reviews

# JUDGE — 72001289 Jackson's Mill

Independent judge (did not sculpt). Evidence: Nomination Text/Photos in cache-wv6, README evidence/match, render-72001289.png, sculpt.py inspected. Pass bar: mean >=3.5, no category <3, footprint fit >=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 4.0 | Three-storey weatherboarded mill block with gable roof, stone base and front hoist door; proportions slightly squat vs 40x36.7 ft. |
| Openings/bays | 3.5 | Regular small multi-pane windows and museum/hoist doors present; third-floor eaves-side window row is questionable for gabled third floor and count vs documented 20 is approximate. |
| Features | 3.5 | Hoist doorway with pulley bar, steps and floor bands present; pulley/rope and river-end open stone foundation token/absent. |
| Materials/color | 4.0 | White weatherboard, green-stained shingle roof and stone foundation match nomination/photo. |
| Footprint fit | 3.0 | Name-convergent match dist 13.6 m, 171.1 m2 (13.5x12.7 m) vs nomination c.136 m2 (12.2x11.2 m); footprint oversize. |

Final scores: 4.0/3.5/3.5/4.0/3.0 = 3.60
Verdict: PASS
Largest discrepancy: Footprint is about a quarter larger than the documented mill plan, making the block squatter than the photo.
Specific fix instructions:
- Optional polish: verify third-floor window placement against photos, model open river-end foundation; footprint oversize is a mapping task, not sculpt fix.
- Regression/detail: window rhythm regular, hoist-door silhouette correct, no dormers/chimneys added without evidence.

footprintProblem: too-big
