---
nrhp_ref: '92001131'
name: Windsor
state: delaware
county: new_castle
city: Port Penn
address: 1060 Dutch Neck Rd., St. Georges Hundred
gers_id: 183e33aa-a4a3-4372-b6be-ec902ded187b
overture_version: 2
status: held
lon: -75.61421924
lat: 39.54670967
eave_height_m: 6.3
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001131
anchor:
  lon: -75.61421924
  lat: 39.54670967
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003130e1864ee752c0d936d60ffbc5434042959a3d50e752c0ae3b2707fdc5434083f755b950e752c055528259fcc5434001eb275250e752c04a6249b9fbc5434006499f5651e752c09e38ca0bfac54340666e19cb4fe752c0816d0e21f8c543405ada04734fe752c0211d1ec2f8c54340d8158e7b4ee752c0b16774acf7c54340af850fdb4ce752c0cdd0d3dbfac54340141ad2f24de752c002261532fcc543403130e1864ee752c0d936d60ffbc54340
  bbox:
  - -75.6143395
  - 39.5466209
  - -75.6140659
  - 39.5467843
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001131 — Windsor

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

- "five-bay, two-story brick building with interior brick chimneys at each gable end. A two-story, gable-roofed, frame wing abuts the rear"
- "overall dimensions of 45' x 19' ... capped by a gable roof sheathed with composition shingle"
- "front (east) elevation is symmetrically fenestrated with a central door and laid in flemish bond accented with two-course belt course and a water table. A hipped-roof frame porch ... shelters the front entry and two windows"
- Photo ph01 front looking SW: shutters, porch over center three bays, end chimneys. Barn/granary/sheds non-contributing, not modelled.

## Match decision

Top candidate chosen: exact Overture name 'Windsor', score 58.7, dist 6.3 m, area 220.4 m2. Identity confident. Footprint oversize/merged north-west of main block; main block sized to text 45x19 ft at footprint front strip, rear frame wing fitted inside footprint, excess (u<-4.5 / v>6.5 in frame) unmodelled.
Chosen GERS 183e33aa-a4a3-4372-b6be-ec902ded187b v2, score 58.7, dist 6.3 m,
area 220.4 m2, Overture height 4.85113525390625, name 'Windsor',
evidence ['dist 6.3m', "name-sim 1.00 'Windsor'"]. NRHP point [-75.61437748699996, 39.546644369000035] (never the anchor).
Anchor = footprint ring vertex-mean (-75.61421924, 39.54670967), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.3 m, total 9.3 m. Eave 6.3/ridge 8.8m two-story brick from ph01, chimneys 9.3. Overture height 4.85m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

Rear wing exact size/position inferred (no rear photo); footprint merged excess unmodelled; rear openings inferred.

## Stage 5 fix (fixer NF35, judge NJ32 HELD)
Largest discrepancy was oversize near-square rear frame wing bulking behind/above main block in merged footprint. Shrunk wing from 8.0x9.0 m (eave 5.8/ridge 7.6) to 4.5x7.0 m (eave 5.4/ridge 6.9), east wall on footprint step u=3.7, side windows/rear door recentred; west/north merged excess (barn/granary/sheds, non-contributing) left unmodelled. Also: four porch posts with arcade beam and arch brackets (ph01), facade shutters, chimney corbels below caps. Render checked; rounds/stage-5.gltf byte-equal to candidate.gltf (cmp).

## Judge reviews

# Judge — 92001131 (separate critical judge NJ32, did not sculpt)

Final scores: 2.5/3.5/3.0/4.0/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Rear frame wing is an oversize near-square block whose roof bulks behind/above the main block; footprint excess is merged and unmodelled.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps); pass requires mean >=3.5, none <3, footprint >=3. Materials judged from sculpt.py palette/texture, not renderer wall default. Evidence: README, sculpt.py, candidate render, nomination text/photos in cache-NC31.

Identity confident by exact Overture name 'Windsor' and main block sized to text 45x19 ft with correct five-bay facade, belt course and water table. Hipped porch is present but photo porch arcade/arches and shutters are missing, only three columns, and chimney caps read flattened. Palette brick main, pale frame wing and grey composition roof is correct. Footprint fit fails: merged north/west excess, wing fitted inside it at wrong scale.

## Re-judge — stage 5 (independent re-judge NR28, did not sculpt or fix)

Re-judge scores: 3.5/3.5/3.5/4.0/2.5 = 3.4
Verdict: HELD
Largest discrepancy: Merged footprint west/north excess (roughly half the polygon) remains unmodelled; the shrunk rear wing's scale/position is inferred and its documented shed porches and chimney pile are absent.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps); pass requires mean >=3.5, none <3, footprint >=3. Verified candidate.gltf is byte-identical to rounds/stage-5.gltf (cmp) and rendered the candidate myself; compared against nomination text/photos in cache-NC31 and the prior JUDGE.md. Materials scored from sculpt.py palette/texture (brick WALL 0.55/0.33/0.26, grey composition roof, pale trim frame wing), not the flat renderer's beige walls.

Identity confident: exact Overture name 'Windsor', main block sized to text 45x19 ft on the footprint front strip. Stage-5 fix genuinely improves the building: rear wing shrunk from the oversize near-square block to a lower 4.5x7.0 m wing that no longer bulks above the main roof, four porch posts with arcade beam/brackets, facade shutters and chimney corbels added — massing and features rise, no window-regularity regression. But shrinking the wing reduces footprint coverage, and the merged west/north excess (barn/granary/sheds area) is still about half the polygon, so footprint fit stays below the bar and the mean below 3.5. Secondary gaps: porch arches read as rectangular tabs, chimney caps still flat/wide against ph01's tall stacks, gable-end fenestration inferred.
