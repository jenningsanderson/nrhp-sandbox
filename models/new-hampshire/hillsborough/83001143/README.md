---
nrhp_ref: 83001143
name: Whittaker, Caleb, Place
state: new-hampshire
county: hillsborough
city: Weare
address: Perkins Pond Rd.
gers_id: d623778b-3c64-4782-a5e7-6e8f988ca23d
overture_version: 4
status: finished
lon: -71.74079133333333
lat: 43.046243000000004
eave_height_m: 3.2
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001143
sculpt: sculpt.py
anchor:
  lon: -71.74079133333333
  lat: 43.046243000000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004819710168ef51c0cea5b8aaec854540637c98bd6cef51c0b1c05774eb8545406f2a52616cef51c071395e81e8854540e94482a966ef51c011fddafae98545400d1b65fd66ef51c09f211cb3ec854540779d0df967ef51c01c430070ec8545404819710168ef51c0cea5b8aaec854540
  bbox:
  - -71.741012
  - 43.046158
  - -71.740641
  - 43.046286
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 83001143 — Whittaker, Caleb, Place

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1765 1-story Cape Cod clapboard cottage unfinished loft, gable roof, large off-center/center brick chimney, equal-length west addition, well house projecting north, 1902 dormers/new sash/open east porch, small attached barn west c.1815 gable large south/north doors. Photos mostly interior (panelled rooms, loft stair, door); exterior form from Section 7.

## Match decision

Chosen GERS `d623778b-3c64-4782-a5e7-6e8f988ca23d` v4, score 34.4, dist 5.6 m,
area 284 m², sources Microsoft ML Buildings. score 34.4, dist 5.6m, 284m2 elongated 29x10m house+addition+barn plan; next candidate 208.7m rejected.
Identity: confident (score>=34).
Anchor = footprint ring vertex-mean (-71.74079133333333, 43.046243000000004), never the NRHP point
(-71.74102208299996, 43.04629797700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 10°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

5. Stage-5 fix (judge 3.40, largest: separate barn/addition reading): barn weathered tone, lower ridge, shadow seams at house/addition/barn junctions, large barn doors north+south, loft light, regular addition door/sash north+south, well-house projection enlarged with windows, east porch rail.

Heights eave 3.2 m / total 5.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83001143 Whittaker, Caleb, Place
Judge agent: separate judge
Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Separate barn/addition reading with clearer door/window rhythm and well-house projection.
footprintProblem: merged
1-story Cape, equal west addition and attached barn elongated plan matches Section 7/photo.
Sash/door placement plausible but sparse; barn large door present, north doors weak.
Large brick chimney, two dormers, east porch and well house present.
Clapboard palette correct. 284m2 footprint merges house+addition+barn, score34.4.
Regression/detail: window regularity and silhouette details checked against NPS text/photos in render + sculpt.py; no signage modelled.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Thin red shadow seams at the junctions read as applied strips; soften them to a recessed joint.
footprintProblem: merged
Improvement vs prior 3.40: barn separated by weathered tone, lower ridge and junction seams, large barn doors north+south with loft light, regular addition door/sash both sides, enlarged well-house projection and east porch rail.
Regression check vs stage 3: openings remain regular, dormers/chimney silhouette unchanged, added detail is documented; only the seam strips are slightly graphic.
284 m2 footprint merges house+addition+barn as documented (score 34.4), footprint fit 3, pass bar met.
