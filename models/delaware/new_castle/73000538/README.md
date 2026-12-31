---
nrhp_ref: '73000538'
name: Dilworth House
state: delaware
county: new_castle
city: Port Penn
address: Off DE 9
gers_id: d60a6794-7441-4f0e-a8eb-dac2a8b072a8
overture_version: 2
status: held
lon: -75.60424476
lat: 39.51805828
eave_height_m: 6.3
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000538.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000538.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000538
anchor:
  lon: -75.60424476
  lat: 39.51805828
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000079889004abe652c0a0d67e7c53c24340017d6cdcace652c0b2d1de8552c2434043b4b16dace652c0a74302a150c24340dd8ce43cade652c0f5b2374250c243400dcc65feace652c0cb4d2f8c4fc243402acb6b80ade652c0bab42b3e4fc243402a583e26ade652c0e4afda464dc2434090db2f9face652c0f015dd7a4dc243409cb7fb66ace652c08bc635994cc2434073558feaaae652c06d93e57f4dc243401a805715abe652c01faee64a4ec24340e4277a85aae652c0a891f1834ec243407fa4880cabe652c0dd9e7b6a50c24340a338ec63aae652c0bfb3e2c050c2434079889004abe652c0a0d67e7c53c24340
  bbox:
  - -75.6043397
  - 39.5179626
  - -75.6041498
  - 39.5181728
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000538 — Dilworth House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (not yet judged).

## Evidence

Text Sec.7 + Photos pp.1-3 viewed (west facade, view from west, view from south). 'main portion of the house consists of two separate 2-1/2-story' brick sections; 'frame wing was added to the rear'; 'west gable wall is laid in Flemish bond with diapering', stepped belt course + eave band; 'built in two sections, each three bays wide with a central door; a seam in the brickwork of the south facade'; belt course 'broken by the second-story windows'; 'second story is marked by only three windows, asymetrically placed'; segmental arches. Photos show screened porch on west/south, dormers in roof, white frame rear wing with metal roof.

## Match decision

Top candidate accepted: exact name 'Dilworth House', point-in-footprint, score 115.0, 234.9 m2 = brick main + rear frame wing.
Chosen GERS d60a6794-7441-4f0e-a8eb-dac2a8b072a8 v2, score 115.0, dist 0.0 m,
area 234.9 m2, Overture height 4.758737087249756, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Dilworth House', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Dilworth House'"]. NRHP point [-75.60423665299999, 39.51804378200006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.60424476, 39.51805828), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: West brick section u[-7.6,0] v[-7.9,1.6], east section u[0,5.9] v[-5.4,1.6] (footprint SE step), both gable axis u; rear frame wing u[-0.5,9.4] v[1.6,11.0] pale walls, gable axis v; screened/shed porch along south-west front.

1. Massing (stage-1): footprint-rooted volumes and roof forms per evidence above.
2. Openings/features (stage-2): doors/windows/bays per Section 7 and photos.
3. Materials/refinement (stage-3 = candidate): palette/texture (brick), bands,
   chimneys/dormers/porch detail as documented.

Heights: eave 6.3 m, total 9.2 m. Main eave 6.3/ridge 9.2 m (2.5 story, Photos), frame wing eave 4.9/ridge 7.3; Overture height 4.76 m below ridge, not total.
Uncertainties: Section split/offset inferred from footprint step + seam text; porch extent from Photos pp.1-2 (screened, later); dormers visible in photos but not in text; rear openings inferred; anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 (fix round NF9)
Judge HELD (2.8): screened porch on the long south front while Photo
p.1 shows it across the west gable facade; rear wing a square
pyramid-roof block; segmental-arch windows rendered as tall distorted
black triangles; red brick rendered pale beige.
Fix: screened porch moved to the west gable facade (u[-9.0,-7.6]
across v[-7.6,1.3]): deck, shed roof rising to the gable wall, dark
screen panels with returns, skirt and posts/mullions per Photo p.1;
south porch removed. Rear frame wing refit to its footprint plan
(~10x7 m, not square): u[-0.5,9.4] v[3.4,11.0], lowered eave
4.9->4.4 m / ridge 7.3->6.0 m, ridge along the long u axis with
gable ends, low rear link to the main block, chimney on the new
ridge, wing windows adjusted. Arch windows replaced with regular
rectangular windows of the same bays/heights (segmental arch is
shallow; flat heads read regular and undistorted). Brick palette:
WALL deepened to red brick [0.46,0.22,0.16] with wall
baseColorFactor set (lightened texture, no double-darkening) so the
brick reads red vs the pale frame wing. Regression: two 3-bay
sections, three asymmetric second-story south windows, belt/eave
bands, dormers, chimneys, footprint/GERS/anchor unchanged.
Rendered with pipeline/render_gltf_png.py and viewed vs Photos
pp.1-3: red brick main, dark screened porch visible at the west
gable end, wing a low long gable block behind. candidate.gltf
rebuilt no-args, copied byte-identical to rounds/stage-5.gltf
(cmp verified).

## Judge reviews

# Judge NJ11 — 73000538
Final scores: 3.0/2.5/3.0/2.0/3.5 = 2.8
Verdict: HELD
Largest discrepancy: Screened porch is on the long south front, while Photo p.1 shows it across the west gable facade; rear wing also reads as a square pyramid-roof block.
footprintProblem: none
Identity confidence: High — exact name, point-in-footprint, 234.9 m2 main+rear wing.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Massing: two 2.5-story brick sections with offset and rear frame wing, but wing 9.9x9.4 m with steep roof overwhelms photo's lower white wing. Openings: each section three bays/central door and only three asymmetric second-story south windows correct in code, but segmental-arch windows render as tall distorted black triangles. Features: belt/eave bands, dormers, chimneys present; diapered Flemish west gable not legible. Materials: red brick renders pale beige, losing brick identity (wing pale is correct). Footprint: good name/area fit.
Separate critical judge; did not sculpt. Compared README/sculpt.py, cached nomination text/photos (cache-NC9), and render in judge-scratch-NJ11/73000538.png. Pass bar mean>=3.5, no category <3, footprint>=3.

# Re-judge NR10 — 73000538 (stage-5)
Re-judge scores: 3.5/3.0/3.5/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: South-front windows still render as distorted black X/triangle wedges despite the rectangular-window fix, and the rear wing remains a bulky blank pale block.
footprintProblem: none
Identity confidence: High — exact name, point-in-footprint, 234.9 m2 main+rear wing.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Stage-5 improvements verified in render judge-scratch-NR10/73000538.png vs Photos pp.1-3 (cache-NC9): screened porch moved to west gable facade (dark screen at left end), rear wing refit long/low (eave 4.4/ridge 6.0, ridge along long axis, no pyramid), two 3-bay brick sections with offset, only three asymmetric second-story south windows, belt/eave bands, dormers, chimneys retained — no massing regression. Openings held at 3.0 for the persisting X/triangle window rendering (regularity defect; panelization as in 73000545 not applied here) and sparse wing fenestration; diapered Flemish west gable still not legible behind porch. Materials on palette/baseColorFactor, renderer beige not penalised: wall red brick [0.46,0.22,0.16] now reads red vs trim pale wing [0.88,0.83,0.72]. candidate.gltf byte-identical to rounds/stage-5.gltf. Separate judge; did not sculpt/fix. Pass bar mean>=3.5, none<3, footprint>=3 — mean 3.4 fails.
