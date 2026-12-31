---
nrhp_ref: '93000633'
name: Galloway--Walker House
state: delaware
county: new_castle
city: Newport
address: 107 John St., Christiana Hundred
gers_id: 7ef14e05-5cf8-4ecd-9e20-59cb397ec5d3
overture_version: 2
status: finished
lon: -75.6105956875
lat: 39.712327862500004
eave_height_m: 3.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000633.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000633.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000633
anchor:
  lon: -75.6105956875
  lat: 39.712327862500004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005bd3bce314e752c00d422f922cdb434061c1a2c714e752c085ee92382bdb434014e8137912e752c06d36fba82bdb43404afbd5d212e752c07143e7902fdb43402b3bb31314e752c04d9b16612fdb434079060dfd13e752c02a690fc52edb43406d9d6e8f14e752c024360eab2edb43401971016814e752c042f9cca32cdb43405bd3bce314e752c00d422f922cdb4340
  bbox:
  - -75.61065
  - 39.7122565
  - -75.6105025
  - 39.7123891
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000633 — Galloway--Walker House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

'1-1/2-story gambrel roofed dwelling' mid-18th c., west side of South John Street facing east; northern three bays original brick (painted, English bond, beveled water table), late-19th-c. full-height frame addition against south gambrel end extending to four bays, weatherboarded with Victorian glazed door; east central entrance flanked by 6/12 sash, shed dormer 6/6 on lower gambrel slope above southern bay, west elevation two smaller windows, 'modern shed-roofed porch projects from the eave ... to span the east facade, and wraps around the north end' (enclosed there), north second story two sash, brick chimney exits from peak, south end two sash each level + exterior furnace flue. Photo p.1 north/east viewed.

MATCH: Top candidate chosen by exact name 'Galloway-Walker House' (name-sim 1.00, score 36.7) over nearer 1241 m2 unnamed candidate (dist 11 m, oversize/merged). NRHP point 28.3 m off. Footprint depth includes east porch; brick/frame split at v=-2.8 and porch strip u>5.2 inferred from text/photo.

Identity confidence: confident on identity (exact name); footprint split inferred. Chosen GERS 7ef14e05-5cf8-4ecd-9e20-59cb397ec5d3 v2,
score 36.7, dist 28.3 m, area 134.5 m2,
Overture height 3.3130764961242676, name 'Galloway-Walker House', evidence ["name-sim 1.00 'Galloway-Walker House'"].
NRHP point [-75.61070883299999, 39.71200600700007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.6105956875, 39.712327862500004), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 3.4 m, total 7.8 m. Eave 3.4/gambrel ridge 6.8, chimney 7.8 m from 1.5 stories + photo; Overture height 3.31 m is eave-scale.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled above and in the sculpt.py docstring.

## Stage-5 fix (fixer NF37, judge NJ35 HELD 3.20)
Largest discrepancy addressed: original brick section deepened from u −2.5…5.2 to u −5.0…5.2, the same depth as the frame addition, eliminating the invented west-wall step and filling the footprint depth; west brick windows, north second-story windows, water-table band and north porch wrap moved/widened to match, and the gambrel profile now spans the full depth. Related judge items: north porch wrap enclosed with a fenestrated wall (three windows) and west return; brick peak chimney recentred on the gambrel peak (u=0.1) and chimney + south furnace flue changed from pale wall material to accent. Render checked (cache-NC33/fix-93000633.png): west elevation flush, no step, enclosed north porch visible. `rounds/stage-5.gltf` byte-equal to `candidate.gltf` (cmp clean).

## Judge reviews

# Judge NJ35 — 93000633

Final scores: 3.0/3.5/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Original brick section modelled about 2.5 m shallower than the frame addition, creating a west-wall step absent from text and footprint.
footprintProblem: too-small

Massing/roof 3.0: 1.5-story gambrel form, east shed porch with north wrap, shed dormer, peak chimney and south flue are present, but brick section depth (u -2.5 to 5.2) vs frame addition (u -5.0 to 5.2) invents a step; addition against the south gambrel end should share the gambrel-end depth. Openings/bays 3.5: east central entrance flanked by two sash, frame glazed door, west two windows, north two second-story and south two per level match text; enclosed north porch fenestration absent. Features 3.5: dormer (gable approximation of shed dormer), porch columns/roof slabs, water table, chimney and flue present; north porch wrap is open not enclosed. Materials/color 3.5: WALL pale painted brick [0.84,0.81,0.74] brick texture and light trim frame addition with dark roof match photo/text broadly, but brick chimney/flue use pale wall material (palette scored, not render). Footprint fit 2.5: exact-name footprint extents are filled overall, yet the northern brick section underfills the footprint depth on the west. Identity confidence: confident on identity (exact name-sim 1.00) despite NRHP point 28.3 m off; footprint split is the problem, not identity.
Identity: confident

## Re-judge NR29 (independent, stage-5)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Shed dormer is modelled as a gabled dormer and the enclosed north porch gets three regular windows where the photo shows one small horizontal window; chimney/flue are near-black accent rather than brick.
footprintProblem: none

Candidate verified byte-identical to rounds/stage-5.gltf (cmp clean) and rendered fresh; compared with nomination Section 7 and Photo p.1 (north/east) in cache-NC33. Massing/roof 3.5: stage-5 fixes the prior largest discrepancy — brick section deepened to u -5.0..5.2, flush with the frame addition, invented west-wall step gone, gambrel profile spans full depth; 1.5-story gambrel, east shed porch with north wrap and peak chimney match text/photo, though porch roofs are flat slabs rather than sloped shed roofs. Openings/bays 3.5: east central entrance flanked by two sash, frame glazed door, west two smaller windows, north two second-story sash, south two per level all match; enclosed north porch now fenestrated (count/form simplified, see above), no regression in bay regularity. Features 3.5: enclosed north porch with west return, water table, porch columns, dormer, peak chimney recentred at u=0.1 and south furnace flue present; dormer form wrong (gable for shed). Materials/color 3.5: scored from sculpt.py palette, not the flat render — WALL pale painted brick [0.84,0.81,0.74] brick texture, light trim frame addition and dark roof [0.38,0.36,0.34] match photo/text; chimney/flue accent [0.16,0.18,0.2] is too dark for brick, an overcorrection from the prior pale wall material. Footprint fit 3.5: exact-name footprint now filled in depth with no underfill; porch/wrap extents align with footprint overall. Identity confidence: confident — exact name 'Galloway-Walker House' (name-sim 1.00) despite NRHP point offset.
Identity: confident
