---
nrhp_ref: '79003104'
name: Lewden, John, House
state: delaware
county: new_castle
city: Christiana
address: 107 E. Main St.
gers_id: ddac2a27-7bc9-4b83-9020-a38c78f0864d
overture_version: 2
status: finished
lon: -75.65562161
lat: 39.66347628
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003104.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003104.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003104
anchor:
  lon: -75.65562161
  lat: 39.66347628
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000469a7807f8e952c0a0e5d429ead44340d5b95807f6e952c09b768c86e7d4434024d0059af4e952c0d0697121ead44340ee71f096f5e952c0f3afe595ebd443404705a96ff4e952c0b0a07ab5edd443405f44db31f5e952c0e59997c3eed44340295f2bfcf4e952c0036b8b21efd443408e80c0b9f5e952c06ded331df0d443402959f388f6e952c0b515fbcbeed44340dba73eebf5e952c01b3dc8fcedd44340469a7807f8e952c0a0e5d429ead44340
  bbox:
  - -75.6557635
  - 39.6633156
  - -75.6555442
  - 39.6635777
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003104 — Lewden, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos facade/entrance viewed. Quoted: 'two-story, brick, center-hall, one-room-deep plan plantation house'; 'five-bay, center-door fenestration and brick walls laid in plain Flemish bond'; 'twelve-over-twelve pane' first floor, 'twelve-over-eight' second; doorway with 'two Roman Doric columns' carrying 'a full entablature' under 'a shallow shed roof'; 'two-story brick carriage shed (c. 1800) off the southeast corner'; demolished two-bay wing's gable end 'sheathed with Colonial-revival beaded edge weatherboard'.

Identity confidence: confident. Chosen GERS ddac2a27-7bc9-4b83-9020-a38c78f0864d v2,
score 47.4, dist 10.2 m, area 253.3 m2,
Overture height 10.111000061035156, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "John Lewden House",
evidence ['dist 10.2m', "name-sim 0.71 'John Lewden House'"]. NRHP point [-75.65543460699996, 39.663538163000055] (never the anchor).
Match decision: Accept top candidate (score 47.4 >= 34, exact Overture name 'John Lewden House', dist 10.2 m). Footprint is merged: main house read as the NW strip u-14.6..-2.7, v-3.1..3.6 (11.9x6.7 m, one-room deep, facade NW), carriage shed as the SE block v-10.1..-3.1, altered north wing/connector as the NE blocks; subordinate fabric modelled low and flagged, not asserted as 1770 fabric.
Anchor = footprint ring vertex-mean (-75.65562161, 39.66347628), unverified.
No Mapillary used; NPS text/photos sufficient.

## Model / stages / heights

2-storey Flemish-bond brick 5-bay centre-door house, steep shingle gable, end chimneys, Doric door surround; merged carriage-shed/wing fabric subordinate.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.4 m. Eave 6.2/ridge 9.0 m, chimneys 9.4 m from two-storey facade Photo p.1 proportions; Overture height 10.11 m is above ridge, not used as eave.
Uncertainties: unseen elevations follow the documented bay rhythm;
footprint_problem=merged — merged/oversize footprint portions are
modelled as lower inferred wings/extensions and flagged, not asserted as
nomination fabric. Status held pending independent judge.

5. Stage-5 fix (NF14, judge NJ14 largest discrepancy): added the missing
   centre-bay second-floor facade window over the centre door (t=0.5, same
   1.0 m / z 3.9–5.7 as the other upper windows), restoring the documented
   five-bay upper floor (Photo p.1); also added the dark louvered shutters
   flanking all five second-floor facade windows, as in Photo p.1 (judge's
   secondary note). No massing/silhouette change. Ran sculpt.py no-args,
   candidate.gltf copied to rounds/stage-5.gltf (cmp identical), rendered
   and viewed (default + flipped facade view; centre window partly occluded
   by the renderer's roof-triangle painter order, geometry verified in code).

## Judge reviews

Final scores: 3.5/3.0/3.5/4.0/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Facade second floor has only four windows — the centre bay window over the door (clear in Photo p.1, five-bay upper floor) is missing.
footprintProblem: merged

Independent critical judge NJ14 (did not sculpt). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Renderer beige walls not penalised; materials judged from palette/baseColor/texture in sculpt.py (brick WALL [0.52,0.30,0.24], TEXTURE=brick, roof [0.42,0.38,0.34]).

Justification: Main block (11.9x6.7 m, one-room-deep, eave 6.2/ridge 9.0 m, steep gable, gable-end chimneys) matches Sec.7/Photo p.1 well, and the Doric-column door surround with entablature/shed cap, pale raised-panel first-floor shutters and steps are present. Against that: the missing centre upper window breaks the documented five-bay rhythm (openings 3.0, regular otherwise); dark louvered second-floor shutters are absent; and the merged-footprint subordinate fabric — full-width carriage shed (ridge 7.0 m), connector and north wing — collectively rivals the main house in volume rather than reading subordinate, so massing/footprint fit are capped despite the plausible main-strip reading of the merged polygon.

Identity: Confident — exact Overture name "John Lewden House", 10.2 m, form/address converge. Merged footprint decomposition is inferred and flagged, not asserted as 1770 fabric.

Re-judge scores: 3.5/3.5/3.5/4.0/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Merged-footprint subordinate fabric (carriage shed, connector, north wing) collectively rivals the main house in volume rather than reading clearly subordinate.
footprintProblem: merged

Independent re-judge NR12 (separate judge, did not sculpt/fix). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Candidate rendered (default + reversed facade projection in judge-scratch-NR12; candidate.gltf identical to rounds/stage-5.gltf) and compared with cache-NC15 Photo p.1 / Sec.7 and prior JUDGE.md. Stage-5 fix verified: centre-bay second-floor facade window added at t=0.5 (z 3.9-5.7, same size as other upper windows; partly occluded in render by painter-order roof/door-cap triangles, geometry confirmed in sculpt.py), restoring five-bay upper floor over centre door; dark louvered shutters now flank all five second-floor facade windows, pale raised-panel shutters remain first floor, matching Photo p.1. No regression: massing, steep gable, gable-end chimneys, Doric columns/entablature/shed cap and steps unchanged; openings regular. Materials judged from palette, not renderer beige: brick WALL [0.52,0.30,0.24], TEXTURE=brick, roof [0.42,0.38,0.34], dark accent shutters. Remaining cap is merged footprint decomposition (main NW strip plausible, subordinate volumes oversized/inferred), footprint fit held at 3.0. Identity: confident — exact Overture name "John Lewden House", form/address converge; merged portions flagged, not asserted as 1770 fabric.
