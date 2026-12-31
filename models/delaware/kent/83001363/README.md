---
nrhp_ref: '83001363'
name: Benjamin Blackiston House
state: delaware
county: kent
city: Kenton
address: Off DE 6
gers_id: f468d5b7-85fb-4496-8b40-2944dbf879c3
overture_version: 1
status: held
lon: -75.73688603999999
lat: 39.25200206
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001363.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001363.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001363
anchor:
  lon: -75.73688603999999
  lat: 39.25200206
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000de0b827d2aef52c0087d44a742a04340f67b629d2aef52c0f78d548440a04340d49ae61d27ef52c0560c570740a04340bc2a06fe26ef52c067fb462a42a04340de0b827d2aef52c0087d44a742a04340
  bbox:
  - -75.736976
  - 39.251954
  - -75.7367549
  - 39.2520341
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 4e6d4970-99a8-433b-b68d-cc53d0ad9ec8
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001363 — Benjamin Blackiston House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1320: c.1760 '3-bay, 1-1/2-story, frame house on raised brick foundation', Penn plan, enlarged to 6 bays with east gable addition; core 36x18ft, interior gable-end chimneys, Federal dormers by 1803; by 1842 '2-story, 3-bay frame service wing' east gable end; early-20th-c 1-story rear sheds; brick-patterned asphalt shingle siding, metal roof. Photo NW: long north facade, dormers, tall end chimneys, raised brick foundation, vacant/deteriorated.

MATCH: TOP candidate chosen: named 'Benjamin Blackiston House' OSM, score47.9 dist8.1m area134.3m2, 18.5x7.2m rectangle = core+ east wing+rear sheds merged in one outline; core/wing split inferred from 36ft core length. Identity high (name+distance+length).
Chosen GERS f468d5b7-85fb-4496-8b40-2944dbf879c3 v1, score 47.9, dist 8.1 m, area 134.3 m2, Overture height None, sources ['OpenStreetMap'], name Benjamin Blackiston House, evidence ['dist 8.1m', "name-sim 0.64 'Benjamin Blackiston House'"]. NRHP point [-75.73673373899999, 39.25209066800005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.73688603999999, 39.25200206), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (shingle-wall), trim bands, cornices/chimneys/porches/dormers as documented.

Heights: eave 4.6 m, total 8.2 m. Core eave 4.6/ridge 7.4m (1.5-story), wing eave 5.0, chimneys 8.2m from Photo proportions; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring. Footprint problem: single rectangle merges core, east wing and rear sheds; split/depths inferred.

## Stage 5 fix (KF9, after HELD judge KJ8)
Full-length rear shed strip broken into two low (2.25 m) pale segments with a gap
and grey shed roofs, no longer dominating; raised foundation now whitewashed
trim-slot, core+wing only. Brick-pattern asphalt-shingle walls in brown-red accent
slot with brick texture, windows dark roof slot. Federal dormers enlarged
(1.35x1.55 m, proud of eave) as north pair per photo plus inferred mirrored south
pair. Render checked: dormers legible, sheds subordinate, chimneys/foundation read.

## Judge reviews

Final scores: 3.5/3.0/3.0/3.0/3.0 = 3.1
Verdict: HELD
Largest discrepancy: Full-length rear shed strip and merged rectangle dominate render and bury Federal dormers/facade rhythm seen in northwest photo.
footprintProblem: merged

Judge KJ8, separate critical judge, did not sculpt. Rendered candidate.gltf and compared with cache-K8 nomination text/photos (northwest exterior; interior excluded).
Identity: high (named Benjamin Blackiston House, 8.1m, 18.5x7.2m length fits core+east wing+rear sheds).
Massing/roof 3.5: 1.5-story core, 2-story east service wing, rear sheds and tall chimneys present, split/depths inferred from merged rectangle. Openings 3.0: core 3-bay and wing bays regular but sparse vs 6-bay enlarged facade. Features 3.0: dormers/chimneys/raised foundation attempted, dormers poorly legible/buried, foundation not brick-distinct. Materials 3.0: shingle-wall/metal roof intended but render pale tan, brick-pattern asphalt not read. Footprint 3.0: single merged rectangle, core/wing/shed splits inferred.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.0/3.5/3.0 = 3.2
Verdict: HELD
Largest discrepancy: Enlarged dormers now read but their oversized pale cheeks, with pale gable triangles, dominate the brown shingle walls unlike the small Federal dormers and shingle-clad gables in the northwest photo.
footprintProblem: merged
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Candidate verified identical to rounds/stage-5.gltf; rendered both obliques and compared with cache-K8 text/photo. Stage-5 fix partly addressed the prior largest discrepancy: the rear sheds are now two low pale segments with a gap and no longer bury the facade, the raised foundation reads, and brown-red brick-pattern walls replace the pale tan. Massing 3.5 — 1.5-story core, 2-story east service wing, three tall chimneys and subordinate rear sheds match the long NW elevation, though core/wing split and depths remain inferred. Openings 3.0 — regular but sparse against the enlarged 6-bay facade; wing upper windows present, core correctly without a full upper row. Features 3.0 — dormers/chimneys/foundation present, but dormer scale/cheeks and pale gables are a silhouette regression in complexity without evidence; no window-irregularity regression. Materials 3.5 — brick-pattern asphalt shingle colour and dark metal roof now read, pale sheds/foundation plausible. Footprint 3.0 — named identity high (8.1 m, length fits core+wing+sheds) but the single merged rectangle still forces inferred splits, so mean and openings/features keep it below the pass bar.
Identity confidence: high.
