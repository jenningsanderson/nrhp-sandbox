---
nrhp_ref: '83001349'
name: Jefferson Lewis House
state: delaware
county: kent
city: Kenton
address: DE 42
gers_id: 793d32cd-85fd-4569-b058-16178f61b29e
overture_version: 2
status: finished
lon: -75.63268267272727
lat: 39.213262436363635
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001349.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001349.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001349
anchor:
  lon: -75.63268267272727
  lat: 39.213262436363635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a75e12c27ee852c096c4a39e4f9b4340126bf12980e852c073e08be54c9b4340077e54c37ee852c0df26ed574b9b43404268f3ee7ee852c0eb02b91f4b9b4340259a9bca7de852c07b1ffde5499b4340966c86657de852c0d436b4b74a9b43401f813ffc7ce852c0c8748d3b4a9b4340617369577ce852c0a4f496bc4b9b4340aeb1f09a7ce852c0e51137024c9b43408591031b7ce852c014aa40d24c9b4340a75e12c27ee852c096c4a39e4f9b4340
  bbox:
  - -75.6328225
  - 39.2131927
  - -75.6325748
  - 39.2133673
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 749825ef-c987-4d77-a77d-c163a3a2b46b
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001349 — Jefferson Lewis House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1285: "brick, 2-story, 3-bay, center-hall-plan house" c.1800, "completely stuccoed and painted white", "gable roof with gable-end interior chimneys", box cornice partial returns, late-19th-c. porch over facade entrance, north gable-end entrance with hood, "short frame wing on the rear" mid-19th-c. with rear gable chimney and enclosed porch either side, full basement. Photo p.1 view from East: white 3-bay facade, dark shutters, center porch on slender posts, chimneys at both gable ends.

MATCH: Top candidate chosen: exact Overture name "Jefferson Lewis House", polygon-overlap 1.00, score 47.9, dist 108.1 m to NRHP point (farm tract point, not house), area 217.1 m2. Larger unnamed 665 m2 candidate is farm buildings behind house per text, rejected.

Identity confidence: confident (exact name + form fits footprint). Chosen GERS 793d32cd-85fd-4569-b058-16178f61b29e v2,
score 47.9, dist 108.1 m, area 217.1 m2,
Overture height 3.0481927394866943, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Jefferson Lewis House',
evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.71 'Jefferson Lewis House'"]. NRHP point [-75.63349047119002, 39.21414728731087] (never the anchor).
Anchor = footprint ring vertex-mean (-75.63268267272727, 39.213262436363635), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/chimneys/porches as documented.

Heights: eave 6.0 m, total 9.8 m. Eave 6.0/ridge 9.2 m, chimneys 9.8 m from Photo p.1 proportions (2-story); Overture height 3.05 m is not total, unused.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Footprint problem: merged main+rear wing+porches into one rotated rectangle; split inferred from text.

## Stage 5 fix (2026-12-30)
Judge largest discrepancy (merged rectangle stretching main block): main block
compacted 16.5 m -> 11.0x7.4 m (facade kept at v=5.2), ridge lowered 9.2 -> 8.6 m
(~35 deg pitch), rear wing/enclosed porches rescaled to match, full-extent
plinth replaced with tight plinths, chimneys to 9.2 m. Regular 3-bay facade
(centres -5.5/-1.8/1.9), porch and shutters remapped. Rendered and viewed:
compact house, gable-end chimneys, no window regression. Awaiting re-judge;
merged-footprint split remains inferred.

## Judge reviews

Final scores: 2.5/3.5/3.5/4.0/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Merged rotated-rectangle footprint stretches the 3-bay main block to ~16.5 m wide with an over-steep gable, far longer/steeper than the compact house in the east-view photo.
footprintProblem: merged

Independent critical judge (KJ7, did not sculpt). Rendered candidate.gltf and compared with cache-K7 nomination text/photo (view from East: white 3-bay facade, dark shutters, center porch, gable-end chimneys).
Justification: Massing/roof 2.5 — 2-story gabled main block, rear wing and enclosed side porches are the right components, but inferred split of the merged rectangle makes main block too long/narrow and roof (6.0-to-9.2 m over 6.7 m depth) too steep. Openings/bays 3.5 — regular 3-bay facade, center door, gable-end entrance/windows follow text/photo; unseen elevations inferred. Features 3.5 — center porch on slender posts, dark shutters both floors, box cornice, hood and both gable-end plus rear-wing chimneys present; porch proportions follow the stretched facade. Materials/color 4.0 — white stucco over brick, dark roof/shutters correct. Footprint fit 2.5 — main+wing+porches merged into one polygon; split is inferred, plinth fills full extent.
Identity: confident — exact Overture name 'Jefferson Lewis House' and form fits; 108.1 m NRHP-point distance is the farm-tract point, not evidence of wrong building. Regularity: facade windows regular, no regression; silhouette chimneys correct at gable ends.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/4.0/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Merged main+wing+porches footprint split remains inferred, so rear-wing/enclosed-porch proportions are unverified against the outline.
footprintProblem: merged
Justification: Candidate == rounds/stage-5.gltf (md5 verified), rendered and compared with cache-K7 text/photo (view from East). Stage-5 fix addressed the prior largest discrepancy: main block compacted 16.5m -> 11.0x7.4m, ridge lowered 9.2->8.6m to photo pitch, rear wing/enclosed porches rescaled, full-extent plinth replaced with tight plinths, chimneys 9.2m — massing/roof 3.5. Openings 3.5: regular 3-bay facade (centres -5.5/-1.8/1.9), centre door, gable-end entrance/windows; unseen elevations inferred. Features 3.5: centre porch on slender posts, dark shutters both floors, box cornice, hood, both gable-end plus rear-wing chimneys. Materials 4.0: white stucco over brick, dark roof/shutters. Footprint 3.0: compact model no longer stretches the merged rectangle, but split is inferred and anchor unverified. Regression: facade regular, no complexity without evidence, gable-end chimney silhouette correct. Identity: confident (exact Overture name 'Jefferson Lewis House', form fits; 108.1m NRHP-point distance is the farm-tract point).
