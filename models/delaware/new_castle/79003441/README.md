---
nrhp_ref: '79003441'
name: Greenbank Historic Area (Boundary Increase)
state: delaware
county: new_castle
city: Marshallton
address: Greenbank Mill Road, N. of jct. of DE 41 and DE 2
gers_id: b9a19778-5603-4a51-9895-215e17c9841e
overture_version: 2
status: finished
lon: -75.63322899166667
lat: 39.740657408333334
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003441.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003441.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003441
anchor:
  lon: -75.63322899166667
  lat: 39.740657408333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000bac1ab4088e852c07a02bc60cbde43403fdde5c784e852c0bcf781f5c9de4340b13ca30884e852c07f710404cede43405cab3dec85e852c0131736b9cede4340629923d085e852c007c5a05dcfde434085c88e3287e852c02af7a7f9cfde43406d9dc94887e852c0dd730580cfde4340a296e65688e852c0c5bb6df0cfde434096ba1a8f88e852c00de4349fcede4340eb4b80ab86e852c03d5464becdde434091a45afa86e852c080492a53ccde43400e7beb0d88e852c0380df6cbccde4340bac1ab4088e852c07a02bc60cbde4340
  bbox:
  - -75.6333349
  - 39.7405383
  - -75.6330587
  - 39.7407219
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

# 79003441 — Greenbank Historic Area (Boundary Increase)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS amended Text Sec.7 + Photos (W.G. Philips House, 2300 Greenbank Road) viewed. Quoted: 'The newly added parcel includes the mid-nineteenth-century mill owner's house' across Newport Gap Pike (W.G. Philips House, frame/clapboard, 2-storey 3-bay front + 3-storey hip rear); 'Behind the mill on the same side of Greenbank Road stands the Robert Philips House, a stone structure with a date stone marked "1783"'; 'two-and-a-half stories high with a gable roof pierced by two segmentally-arched dormers on the facade and two gable-roofed dormers on the rear'; 'five-bay facade and a double-pile plan'; 'Victorian porch with its turned posts'; 'Two chimneys break the peak of the roof'.

Identity confidence: confident. Chosen GERS b9a19778-5603-4a51-9895-215e17c9841e v2,
score 60.5, dist 9.5 m, area 278.9 m2,
Overture height 4.6853742599487305, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Robert Philips House",
evidence ['dist 9.5m', 'polygon-overlap 1.00 of footprint']. NRHP point [-75.63314485287984, 39.740457467677416] (never the anchor).
Match decision: Top candidate is Robert Philips House (score 60.5, dist 9.5 m, polygon-overlap 1.00), a distinct contributing building, NOT the Greenbank Mill footprint already modelled under 73000513 (candidate 3, GERS 3d92342c). Modelled here per tranche instruction. Caveat recorded honestly: the 1979 boundary-increase parcel itself is the W.G. Philips House west across Newport Gap Pike, for which no candidate footprint is in the match data (all 5 candidates are the mill-side complex); W.G. Philips House remains unmodelled pending rematch. Footprint merged eastward: stone house read as west block u-9.4..3.8, v-5.2..6.4 (13.2x11.6 m double-pile); east merged fabric modelled as low shed ranges, flagged.
Anchor = footprint ring vertex-mean (-75.63322899166667, 39.740657408333334), unverified.
No Mapillary used; NPS text/photos sufficient.

## Model / stages / heights

Robert Philips House: 2.5-storey stone 5-bay double-pile house, gable roof, 2+2 dormers, 2 ridge chimneys, Victorian facade porch; east merged fabric subordinate. W.G. Philips House (boundary-increase parcel) unmodelled, no footprint in match data.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.8 m, total 10.0 m. Eave 6.8/ridge 9.6 m, chimneys 10.0 m from 2.5-storey stone house text; Overture height 4.69 m is below eave, not used.
Uncertainties: unseen elevations follow the documented bay rhythm;
footprint_problem=merged — merged/oversize footprint portions are
modelled as lower inferred wings/extensions and flagged, not asserted as
nomination fabric. Status held pending independent judge.

5. Stage-5 fix (NF14, judge NJ14 largest discrepancy): facade ground floor
   is now exactly five bays — door-window-window-window-door. Removed the
   two outer ground-floor facade windows that overlapped the end doors and
   moved the doors onto the end bay centres (t=0.14/0.86, aligned under the
   outer upper windows; Sec.7: main door at south end, second entry at north
   end). Upper facade keeps five windows; rear unchanged. Porch steps moved
   from the centre window to the main (south-end) door. No massing/silhouette
   change. Ran sculpt.py no-args, candidate.gltf copied to
   rounds/stage-5.gltf (cmp identical), rendered and viewed (default +
   flipped facade/porch view, no regression).

## Judge reviews

Final scores: 3.5/3.0/3.5/4.0/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Ground-floor facade has seven openings — five windows plus end doors overlapping the outer windows — vs the documented five-bay facade with doors at its two ends.
footprintProblem: merged

Independent critical judge NJ14 (did not sculpt). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Renderer beige walls not penalised; materials judged from palette/baseColor/texture in sculpt.py (stone WALL [0.55,0.50,0.44], TEXTURE=stone, roof [0.34,0.32,0.30]).

Justification: Judged as the Robert Philips House against its README/Sec.7 evidence: 2.5-storey stone double-pile block (13.2x11.6 m, eave 6.8/ridge 9.6 m), gable roof, two ridge chimneys, 2+2 dormers, box cornice and full-width Victorian porch on posts all present. Defects: facade ground floor double-counts the end bays (door at t=0.08/0.92 overlapping windows at t=0.14/0.86; five-bay with end doors implies door-window-window-window-door), facade dormers are generic gable dormers not the documented segmentally-arched form, and the east merged fabric is a very large low shed range (10.1x14.1 m) dominating the foreground rather than reading as flagged subordinate fabric.

Identity scope (flagged, not scored as wrong-building): The model is the Robert Philips House (1783 stone miller's house, exact Overture name, polygon-overlap 1.00) — a contributing building from the previously nominated parcel. It is NOT the 1979 boundary-increase parcel: that is the W.G. Philips House (frame/clapboard, across Newport Gap Pike / 2300 Greenbank Road), which remains UNMODELLED with no candidate footprint in the match data, pending rematch. This ref should not be read as covering the boundary-increase house until W.G. Philips is modelled.

Re-judge scores: 3.5/3.5/3.5/4.0/3.0 = 3.5
Verdict: PASS
Largest discrepancy: East merged fabric is a very large low shed range (10.1x14.1 m) dominating the foreground rather than reading as flagged subordinate fabric.
footprintProblem: merged

Independent re-judge NR12 (separate judge, did not sculpt/fix). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Candidate rendered (default + reversed facade/porch projection in judge-scratch-NR12; candidate.gltf identical to rounds/stage-5.gltf) and compared with cache-NC15 Sec.7/photos and prior JUDGE.md. Stage-5 fix verified: facade ground floor is now exactly five bays, door-window-window-window-door, doors on end bay centres t=0.14/0.86 aligned under outer upper windows (Sec.7 main door south end, second entry north end), overlapping outer windows removed, upper facade five windows retained, porch steps moved to main end door. No regression: 2.5-storey stone double-pile massing, gable roof, two ridge chimneys, 2+2 dormers, box cornice and Victorian porch on posts unchanged. Remaining defects cap scores: facade dormers generic gable form, not documented segmentally-arched; east merged shed oversized. Materials judged from palette, not renderer beige: stone WALL [0.55,0.50,0.44], TEXTURE=stone, roof [0.34,0.32,0.30]. Identity scope (flagged, as prior judge): PASS is for the modelled Robert Philips House (1783 stone house, exact Overture name, polygon-overlap 1.00), a contributing building from the previously nominated parcel; it is NOT the 1979 boundary-increase parcel, the W.G. Philips House across Newport Gap Pike, which remains unmodelled pending rematch — this ref should not be read as covering that house.
