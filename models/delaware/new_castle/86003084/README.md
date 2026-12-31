---
nrhp_ref: '86003084'
name: Bartley--Tweed Farm
state: delaware
county: new_castle
city: Newark
address: Foxden Rd. E of Polly Drummond Rd.
gers_id: 189da21b-462f-4d6b-ba07-3d989e94af41
overture_version: 1
status: held
lon: -75.7159864
lat: 39.7204694875
eave_height_m: 7.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003084
anchor:
  lon: -75.7159864
  lat: 39.7204694875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003c1d7eedcfed52c0c00fbd7b36dc43402a3cc32fd0ed52c0299a62693bdc4340fa693755d2ed52c011fc6f253bdc43400c790437d2ed52c0e397b0ec38dc43405d0fcb0bd5ed52c0ad84ee9238dc4340d559d2f6d4ed52c09c4d470037dc4340e7cafb93d3ed52c06df7bc2c37dc43407052e284d3ed52c0af48a70936dc43403c1d7eedcfed52c0c00fbd7b36dc4340
  bbox:
  - -75.7161283
  - 39.7203991
  - -75.7158159
  - 39.7205631
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003084 — Bartley--Tweed Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7 + Photos 1 (house front),3 (barn/silo across road, not modelled) viewed. Farm: house + barn + carriage house/granary; matched building is house. 'original section 18x18 ft two story one-room-plan stone... attached east circa 1825 two story brick... stone facade brick veneer, gable roof so shallow it appears flat, two-bay facade, two-over-two first / six-over-six second... brick wing nearly twice as wide and significantly taller, symmetrical three-bay center door facade, two-over-two sash, eight-panel door three-light transom, interior end chimney at either end of ridgeline.' Photo 1: pedimented portico, shed porch across stone wing.

Match decision: Top candidate chosen: score 55.9, dist 9.1 m, area 299.1 m2, Overture name 'Bartley-Tweed Farm', class house. Second same-name candidate (87.4 m2, 34.6 m) read as carriage house/granary, rejected by size/class. Identity confident for house; footprint merged with rear/west additions.
Chosen GERS 189da21b-462f-4d6b-ba07-3d989e94af41 v1, score 55.9, dist 9.1 m,
area 299.1 m2, Overture height None, name 'Bartley-Tweed Farm',
evidence ['dist 9.1m', "name-sim 1.00 'Bartley-Tweed Farm'"]. NRHP point [-75.71591029199999, 39.72032393200004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.7159864, 39.7204694875), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: Taller 3-bay brick east wing (portico, end chimneys) + lower 2-bay stone/brick-veneer west wing (shallow gable, shed porch), lower rear north + west arm volumes filling merged footprint.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   porches/columns/chimneys/cupola as documented; lettering not modelled.

Heights: eave 7.2 m, total 10.8 m. Brick wing eave 7.2/ridge 10.0 m, stone wing eave 6.0/shallow ridge 7.4 m, chimneys to 10.8 from Photo 1; no Overture height.
Uncertainties: Rear north block and west arm are inferred additions within merged footprint (not in nomination); stone wing width in footprint exceeds 18 ft text dimension.

## Stage 5 fix (2026-12-31)
Invented rear-north and west-arm volumes (and their invented windows) removed entirely; stone wing cut to its documented 18×18 ft (5.49×5.49 m, u −2.69–2.8 × v −7.4–−1.91) in pale trim to distinguish it from the brick wing, with regular 2-bay front, resized shed porch, and front walls built in bays. Brick wing (nearly twice the stone width, taller, 3-bay, portico, end chimneys) unchanged. Render-checked: two-wing house silhouette matches Photo 1 proportions, no L-shaped complex. Merged-footprint extent beyond the documented house is intentionally not modelled. candidate.gltf = rounds/stage-5.gltf (cmp verified).

## Judge reviews

# Judge — 86003084 Bartley--Tweed Farm (New Castle NJ28, separate critical judge, did not sculpt)

Final scores: 3/3.5/4/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Invented rear-north and west-arm volumes filling the merged footprint dwarf the documented house, and the stone wing is far wider than its documented 18 ft width.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, no category <3, footprint >=3). Judged against cached nomination Text/Photos (cache-NC28) and candidate.gltf render (judge-scratch-NJ28 sheets; fresh renders for all but 86002917, whose cached render was used after renderer timeout). Flat renderer shows textured walls as tan with painter-sort triangles; materials judged from sculpt.py palette/texture, geometry from render + code. Separate critical judge NJ28, did not sculpt.

Justification: Massing: taller 3-bay brick east wing and lower 2-bay shallow-gable west wing match Photo 1, but rear/west additions not in the nomination make an L-shaped complex. Openings: regular brick outer/centre bays, stone-wing 2-bay front and centre door are correct; rear-addition windows are invented. Features: pedimented portico, shed porch across stone wing and both end chimneys are well captured. Materials: brick palette/texture and dark roof suit the brick wing, but the stone/brick-veneer west wing gets the same brick treatment with no stone distinction. Footprint: same-name Overture candidate, yet merged with rear/west additions and stone-wing width exceeds the 18 ft text dimension.

Identity confidence: medium-high for the house — Overture name 'Bartley-Tweed Farm' and two-wing form converge, but merged footprint and invented arms prevent high confidence in extent.

## Re-judge NR24 (stage-5, independent, did not sculpt/fix)
Re-judge scores: 3.5/3.5/4/3/3 = 3.4
Verdict: HELD
Largest discrepancy: Stone wing is now pale cream trim with a noticeably pitched roof, contradicting the text/photo brick-veneer facade and gable 'so shallow it appears flat'; merged-footprint extent beyond the house is unmodelled.
footprintProblem: merged

Candidate verified byte-identical to rounds/stage-5.gltf (cmp) and rendered fresh; compared with cache-NC28 nomination text/Photo 1 (dwelling from southwest) and prior JUDGE.md. Materials scored from sculpt.py palette/texture (brick texture, wall [0.52,0.3,0.24], dark roof [0.3,0.29,0.28], trim [0.88,0.83,0.72]), not the flat render's beige walls. Stage-5 fixes the prior largest discrepancy in massing/footprint: invented rear-north/west-arm volumes and their windows removed, stone wing cut to documented 18x18 ft, brick wing nearly twice as wide/taller with regular 3-bay front, portico, shed porch and end chimneys retained, no opening-regularity regression. Regression: distinguishing the stone wing in pale trim contradicts its brick-veneer facade (stucco is rear/west only), and its 6.0-to-7.4 m roof is far steeper than documented; shed-porch roof also reads steep/oversize. Mean remains below 3.5.
Identity confidence: medium-high — Overture name 'Bartley-Tweed Farm' and two-wing form converge; merged footprint extent uncertain.
