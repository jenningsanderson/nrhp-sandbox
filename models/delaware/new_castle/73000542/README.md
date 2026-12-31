---
nrhp_ref: '73000542'
name: Sutton House
state: delaware
county: new_castle
city: St. Georges
address: Broad and Delaware Sts.
gers_id: 31855857-62a1-463c-a206-3450fde47d4d
overture_version: 2
status: finished
lon: -75.64993008888888
lat: 39.55582261111111
eave_height_m: 8.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000542.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000542.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000542
anchor:
  lon: -75.64993008888888
  lat: 39.55582261111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000040c461c499e952c0391b3c5d27c74340696e85b09ae952c010a2c6ce25c743403c55192197e952c0a85fd85020c743409059ac9795e952c0f438679f22c7434089aaa97697e952c02e313b3025c7434059541fa397e952c082a55fc724c74340d053d3e498e952c0abd61de626c74340f312ad2699e952c034d4cd6a26c7434040c461c499e952c0391b3c5d27c74340
  bbox:
  - -75.6500665
  - 39.5556737
  - -75.6497554
  - 39.5558888
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000542 — Sutton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (not yet judged).

## Evidence

Text Sec.7 + Photo p.1 viewed (view from east; remaining photo pages are tiled scans that timed out rendering, text used for other elevations). 'three-bay, two-and-a-half-story brick structure with a lower rear wing'; front facade 'semicircular fanlight over the portal, which occupies the left bay', flat lintels with dentils; gable facade 'two lines of fenestration occur between the chimney lines', roof extended over gable walls, 'hammer-beam detailing below the eaves'; 'two-story porch presently covers the entire northeast facade of the rear wing'; door on SW facade of rear wing; smokehouse/stable dependencies west NOT modelled. Photo: tall brick gable end, 2 windows per floor x3, fanlight in gable peak, shutters, rear wing with 2-story porch.

## Match decision

Top candidate accepted: exact name 'Sutton House', point-in-footprint, score 115.0, 256.5 m2 = main + rear wing (NE porch notch in footprint). Dependencies excluded.
Chosen GERS 31855857-62a1-463c-a206-3450fde47d4d v2, score 115.0, dist 0.0 m,
area 256.5 m2, Overture height 4.894406318664551, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Sutton House', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Sutton House'"]. NRHP point [-75.64984370299999, 39.555732152000076] (never the anchor).
Anchor = footprint ring vertex-mean (-75.64993008888888, 39.55582261111111), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Main u[3,15.4] v[-6.6,4.4] gable axis u, front v- side 3 bays door at NW/left bay, gable u+ end 2 bays x3 floors + fanlight; rear wing u[-11,3] v[-6.7,2.4] lower, 2-story porch v[2.4,4.4] along NE side filling footprint notch.

1. Massing (stage-1): footprint-rooted volumes and roof forms per evidence above.
2. Openings/features (stage-2): doors/windows/bays per Section 7 and photos.
3. Materials/refinement (stage-3 = candidate): palette/texture (brick), bands,
   chimneys/dormers/porch detail as documented.

Heights: eave 8.6 m, total 12.0 m. Main eave 8.6/ridge 12.0 m (2.5-3 story tall gable, Photo p.1), rear wing eave 6.0/ridge 8.4; Overture height 4.89 m below ridge, not total.
Uncertainties: Nomination compass labels rotated vs footprint axes (front/gable mapped by photo + footprint notch); only Photo p.1 rendered (others timed out), rear/SW openings from text; hammer-beam detail as eave band only; anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

5. Stage-5 fix (judge HELD 3.2, largest discrepancy: pale-beige brick +
   ridge-cap chimneys): WALL darkened to dark red brick [0.36,0.19,0.15]
   and written as baseColorFactor over a light brick pattern
   (texture_from_stage/wall_color_from_stage) so flat renderers ignoring
   the wall texture still read dark brick; trim whitened to
   [0.92,0.90,0.85]. Chimneys rebuilt as full brick gable-end stacks
   (1.6 m wide, inset from gable faces so the peak fanlight stays visible,
   tops 12.9 m vs ridge 12.0 m; rear-wing stack likewise, top 9.2 m).
   Roof overhang eased 0.55->0.35 m. Render checked: dark brick mass,
   both stacks + wing stack visible, gable 2x3 fenestration and fanlight
   unchanged. candidate.gltf = rounds/stage-5.gltf.

## Judge reviews

# Judge NJ11 — 73000542
Final scores: 3.5/3.5/3.0/2.0/4.0 = 3.2
Verdict: HELD
Largest discrepancy: Red brick renders pale beige and gable chimneys shrink to small ridge caps, losing the dark brick mass and chimney lines in Photo p.1.
footprintProblem: none
Identity confidence: High — exact name, point-in-footprint, 256.5 m2 main+rear wing with NE porch notch.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Massing: tall 2.5-3 story main, lower rear wing and two-story NE porch coded; render gable silhouette matches photo's two-window-wide tall end, though roof overhang is heavy. Openings: front three bays with left portal/fanlight, gable two lines x three floors plus peak fanlight match text/photo; shutters absent. Features: fanlight, porch columns/rails, hammer-beam only as eave band. Materials: brick color/texture not visible in render. Footprint: strong fit including porch notch; dependencies correctly excluded.
Separate critical judge; did not sculpt. Compared README/sculpt.py, cached nomination text/photos (cache-NC9), and render in judge-scratch-NJ11/73000542.png. Pass bar mean>=3.5, no category <3, footprint>=3.

# Re-judge NR10 — 73000542 (stage-5)
Re-judge scores: 3.5/3.5/3.5/4.0/4.0 = 3.7
Verdict: PASS
Largest discrepancy: Full chimney stacks are inset behind the gable faces and largely occluded by the roof in render, so the chimney lines of Photo p.1 still barely read; shutters absent, hammer-beam only an eave band.
footprintProblem: none
Identity confidence: High — exact name, point-in-footprint, 256.5 m2 main+rear wing with NE porch notch.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Stage-5 fix verified in render judge-scratch-NR10/73000542.png vs Photo p.1 (cache-NC9): tall 2.5-3 story main, lower rear wing with two-story NE porch, gable two lines x three floors regular dark windows + peak fanlight unchanged (no regression), roof overhang eased. Chimneys rebuilt as full brick stacks to 12.9 m in code, but inset placement hides them behind roof planes from most angles. Materials on palette/baseColorFactor, renderer beige not penalised: wall dark red brick [0.36,0.19,0.15] now reads dark brick vs trim [0.92,0.90,0.85], matching Photo p.1. Footprint strong incl. porch notch; dependencies excluded. candidate.gltf byte-identical to rounds/stage-5.gltf. Separate judge; did not sculpt/fix. Pass bar mean>=3.5, none<3, footprint>=3.
