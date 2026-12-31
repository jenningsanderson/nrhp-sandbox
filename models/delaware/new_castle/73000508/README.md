---
nrhp_ref: '73000508'
name: Darley House
state: delaware
county: new_castle
city: Claymont
address: Darley Rd. and Philadelphia Pike (U.S. 13)
gers_id: 247597d9-0f5f-43de-bf10-8fc4052a233d
overture_version: 2
status: finished
lon: -75.45429713846154
lat: 39.8049109923077
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000508
anchor:
  lon: -75.45429713846154
  lat: 39.8049109923077
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005bbf4f0b14dd52c0261f16c506e743403d8cfff114dd52c0568f45e405e74340b46675bc13dd52c03a820afd02e74340ce9daa8c10dd52c062f5471806e74340f1cc15ef11dd52c06c7dec8909e74340df75919d12dd52c0de0abcee08e743408bbc51d012dd52c0c652245f09e74340de2dda2d13dd52c007b87b1409e743407fe0850813dd52c0c63eb78608e743400232cfa513dd52c00848eaf307e743407304ba4013dd52c0918d51e806e74340ccd655dc13dd52c0f710436106e743405bbf4f0b14dd52c0261f16c506e74340
  bbox:
  - -75.4544034
  - 39.8047787
  - -75.4541351
  - 39.8049786
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000508 — Darley House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos pp.1,3 viewed (front from east, front-door detail). Quoted: '2 1/2 stories high, three bays wide, with three dormers across the front'; 'principal door, in the center bay, is flanked by sidelights and crowned by a rectangular transom; an ornate portico, with large brackets and acorn pendants, covers the entry'; 'scrollwork bargeboard, triple chimney pots'. Photo: pale clapboard, dark shutters, steep gambrel-like roof with three pedimented dormers, brick entry steps.

Identity confidence: confident — exact/near-exact Overture name "Darley House", top candidate score 60.6, dist 4.4 m, area 254.2 m2, evidence ['dist 4.4m', "name-sim 1.00 'Darley House'"], sources ['OpenStreetMap', 'Microsoft ML Buildings']. Match decision: accept top candidate (score >= 34); no reassignment. NRHP point [-75.45417083899997, 39.804809703000046] (never the anchor). Anchor = footprint ring vertex-mean (-75.45429713846154, 39.8049109923077), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Main 3-bay 2.5-storey block (u-9..2, v-10.5..-1.5) with steep roof, 3 front dormers, centre portico; lower rear/side wing filling east footprint (u2..9.4) flagged as footprint-merged addition, form inferred.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands, chimneys/dormers/porches as documented.

Heights: eave 5.6 m, total 8.8 m. Eave 5.6/ridge 8.5 m, chimney pots to 9.45, from 2.5-storey photo proportions; Overture height 4.91 m not used as total.
Uncertainties: unseen elevations follow documented bay rhythm; footprint_problem=merged — merged/oversize footprint portions are modelled as lower inferred wings/extensions and flagged, not asserted as nomination fabric. Status held pending independent judge.

## Stage 5 (fix tranche NF3)
Judge largest discrepancy: merged east wing rivalled the historic block and the gambrel-like roof was a straight gable. Fix: main roof rebuilt as a two-slope gambrel profile (steep lower slope breaking to shallower upper slope, ridge unchanged 8.5 m) with trim bargeboard ribbons along both gable ends for the documented scrollwork bargeboard; merged east range shrunk (u2..7.2, v-8.5..1.0, eave 4.8->3.4 m, ridge 6.9->4.9 m, single window row, invented upper row removed) and its shed annex lowered, so the 3-bay block dominates; documented door sidelights added flanking the centre door. Bay rhythm/dormers/portico/chimney pots unchanged. Rendered with pipeline/render_gltf_png.py and viewed vs nomination photos: gambrel break and bargeboard read on the gable end, wing clearly subordinate. candidate.gltf copied byte-identical to rounds/stage-5.gltf (cmp verified).

## Judge reviews

# Judge review — 73000508 (tranche NJ6, separate critical judge)

Final scores: 3.0/3.5/3.5/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Merged east wing rivals the 3-bay historic block and the photo's gambrel-like roof is a straight gable.
footprintProblem: merged

Identity confidence: Confident: exact Overture name 'Darley House', 4.4 m, score 60.6.

Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Massing: 2.5-storey 3-bay block, steep roof and 3 front dormers read correctly, but straight gable misses gambrel curve/scroll bargeboard silhouette and inferred merged wing is near-equal mass. Openings: regular 3 bays, centre door, dormers align; wing windows invented. Features: portico, brackets, steps, triple chimney pots present; sidelights/transom not distinct. Materials: pale clapboard, dark shutters, grey roof match photo. Footprint: merged/oversize, wing form inferred.
Evidence: README.md + sculpt.py read; cached nomination Text/Photos in cache-NC7 viewed; candidate.gltf rendered with pipeline/render_gltf_png.py into judge-scratch-NJ6/73000508.png and viewed. Pass bar mean >=3.5, no category <3, footprint >=3.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/4.0/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Invented merged east wing is still sizable (though now subordinate) and dormers are plain gabled vs the photo's arched/scroll pediments; left-bay windows partially clip in render (pre-existing, not a stage-5 regression).
footprintProblem: merged
Justification: Stage-5 fix addressed the largest discrepancy: roof rebuilt as two-slope gambrel with bargeboard ribbons reading on the gable end vs photo, east range shrunk/lowered (eave 3.4/ridge 4.9 vs main 5.6/8.5, invented upper window row removed) so the 3-bay 2.5-storey block dominates, and documented door sidelights added. Openings regular 3 bays, 3 dormers aligned, centre portico with brackets/steps, triple chimney pots; pale clapboard/dark shutters match. No regression in bay rhythm. Identity confident: exact Overture name 'Darley House', 4.4 m, score 60.6. Footprint still merged/inferred east lobe, hence 3.0, but rooted and honestly subordinate. candidate.gltf byte-identical to rounds/stage-5.gltf (cmp verified); rendered to judge-scratch-NR3/73000508.png and viewed vs cache-NC7 nomination photos.
