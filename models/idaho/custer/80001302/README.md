---
nrhp_ref: '80001302'
name: Bux's Place
state: idaho
county: custer
city: Challis
address: 321 Main Ave.
gers_id: f618b9f7-0c93-4251-90f6-2dfcf312e245
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.23582883333334
lat: 44.50469633333333
eave_height_m: 6.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001302.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001302.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001302
sculpt: sculpt.py
anchor:
  lon: -114.23582883333334
  lat: 44.50469633333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000048348122168f5cc0bebd6bd097404640c53bc093168f5cc0321ea5129e404640a6ba8097198f5cc09dd497a59d404640f92ea52e198f5cc0a0a4c0029840464029e78bbd178f5cc0828b15359840464071adf6b0178f5cc00c5bb3959740464048348122168f5cc0bebd6bd097404640
  bbox:
  - -114.235937
  - 44.504626
  - -114.235726
  - 44.504824
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001302 — Bux's Place

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 3/2/3/3/2 = 2.60 HELD (JUDGE.md); stage-5 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story horizontal log structure, shiplap/clapboard false front over north gable facade, unpeeled round logs chinked lime/adobe, half-dovetail notching, storefront corner posts + simple cornice, tripartite transomed door/windows under molded entablature, neon sign (lettering not modelled). Photo from northwest: tall pale false front, log east side, gable roof behind.

## Match decision

Chosen f618b9f7 v3 score90 point-in area296m2 bbox16.8x21.9m. Modelled main log block 11.5x19m within footprint (east strip demoted as addition/merged edge), false front north. Rejected 3f155d64 west neighbour.
Anchor = footprint ring vertex-mean (-114.23582883333334, 44.50469633333333), never the NRHP point (-114.23591124799998, 44.50476970900007).
Overture 2026-12-16.0, GERS f618b9f7-0c93-4251-90f6-2dfcf312e245 v3, score 90.0, dist 0.0m, area 296.3m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 11.5x19.0m at offset (-1.2,2.5) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 6.0m / total 7.6m from nomination form and photo proportion.
Wall [0.45, 0.36, 0.27, 1] (baseColorFactor set), roof [0.35, 0.32, 0.3, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture stone.
Gaps: Footprint wider than photo front; east strip demoted. Sign shape omitted, no lettering. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Historic log block inset to 8.8x11.5 m within merged footprint (east/rear extent demoted); tripartite transomed storefront rebuilt with entablature, corner/bay posts and bulkheads; log chinking bands on sides, clapboard texture, plain sign panel (no lettering).
footprintProblem: too-big.

## Judge reviews

# Judge review — 80001302 Bux's Place

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Modelled 11.5x19 m log block is far longer/wider than the photo building and the tripartite transomed storefront is reduced to a single offset opening in the false front.
footprintProblem: too-big

## Assessment
Tall pale false front, brown log sides and gable behind are recognisable; corner posts/entablature/neon form and log chinking are largely absent, texture is stone.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Shrink to documented frontage within footprint, build tripartite storefront with transoms/entablature/corner posts, log texture.

Final scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Tripartite storefront now reads, but invented two-storey side sash and a narrow false-front slit weaken the log-side/false-front contrast; inset scale in merged footprint is estimated.
footprintProblem: too-big
