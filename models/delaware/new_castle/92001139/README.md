---
nrhp_ref: '92001139'
name: Hill Island Farm
state: delaware
county: new_castle
city: Odessa
address: 3379 Dupont Pkwy. (US 13), Appoquinimink Hundred
gers_id: c8bcd93d-69dd-43b1-8c95-156a25a5b9af
overture_version: 2
status: finished
lon: -75.66713625714286
lat: 39.43431372857143
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001139.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001139.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001139
anchor:
  lon: -75.66713625714286
  lat: 39.43431372857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e6536c71b2ea52c01e98929b97b743400f12fd35b4ea52c053639d8598b74340d9fb9ea2b4ea52c0121e238f96b7434011c248d4b0ea52c03d19d29794b74340ff70fcf5afea52c04759bf9998b74340694c2d00b2ea52c07c52dca799b74340e6536c71b2ea52c01e98929b97b74340
  bbox:
  - -75.6672751
  - 39.4342222
  - -75.6669898
  - 39.4343767
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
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

# 92001139 — Hill Island Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

'Two-and-a-half story, five-bay, gable-roofed brick building with interior brick chimneys at each gable end and gabled dormers. The house faces south... A two-story, gable-roofed, frame wing abuts the north wall'; overall 48' x 18', center-passage, rubble stone foundation, composition shingle roof, south Flemish bond with glazed headers, two-course belt course continuing on gable ends (Sec.7 + cont. pp.2-3). Photo p.1 looking northwest: brick 5-bay south front, three gabled dormers, belt course, end chimneys.

## Match decision

Top candidate exact name 'Hill Island Farm', score 58.8, dist 6.2 m, 230.8 m2. Frame u=-18.4deg (ESE): south main strip u-10.23..10.87 x v-7.08..-0.09 (21.1x7.0 m) plus north wing block u-0.43..10.87 x v-0.09..7.2. Footprint main length far exceeds text 48' (14.6 m) - likely merged east addition/outbuilding in Overture/OSM; modelled to footprint with documented five bays, flagged. Identity confident by name/distance/form. Chosen GERS c8bcd93d-69dd-43b1-8c95-156a25a5b9af v2,
score 58.8, dist 6.2 m, area 230.8 m2,
Overture name 'Hill Island Farm', height 4.271762847900391, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['dist 6.2m', "name-sim 1.00 'Hill Island Farm'"]. NRHP point [-75.66707146999994, 39.43417077300006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.66713625714286, 39.43431372857143), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands and
   documented features; lettering not modelled.

Heights: eave 6.8 m, total 10.4 m. Main eave 6.8 m, ridge 9.5 m, chimney tops 10.4 m (two-and-a-half story with dormers, Photo p.1); frame wing eave 5.6 m. Overture height 4.27 m not used.
Uncertainties: Main-strip length vs 48' text dimension is the chief footprint problem; bay rhythm stretched to footprint. Wing fenestration inferred (not in Photo p.1).

## Stage 5 fix (fixer NF34, judge NJ31 HELD 2.9)
Largest discrepancy addressed: main block shrunk from the 21.1 m merged-footprint strip to the documented overall 48x18 ft (14.6x5.5 m), centred on the footprint centre with the south front facade plane kept; five bays, centre door, three dormers, belt/foundation bands, shutters, steps and both gable-end chimneys re-spaced to the documented length. Oversize north frame wing reduced to a subordinate two-story white/trim block (6.6x6.0 m, trim gables) behind the centre passage; invented rear door removed, exposed rear-wall windows added either side of the wing. Regression check: bay/dormer rhythm regular at documented spacing, silhouette now compact two-and-a-half-story as in Photo p.1, no added complexity without evidence. Footprint extent remains a merged outline (flagged, not filled). `rounds/stage-5.gltf` saved byte-equal to `candidate.gltf` (cmp verified); render viewed.

## Judge reviews

# Judge NJ31 — 92001139 Hill Island Farm (separate critical judge, did not sculpt)
Final scores: 2.5/3.0/3.5/3.5/2.0 = 2.9
Verdict: HELD
Largest discrepancy: South main strip is stretched to 21.1 m versus documented overall 48 ft (14.6 m), stretching five bays, three dormers and end chimneys across a likely merged outline.
footprintProblem: merged
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Massing 2.5 — two-and-a-half-story brick main with north frame wing is the right type, but proportions are elongated and the north wing block is oversize. Openings 3.0 — five-bay centre-door rhythm and three dormers present yet bay spacing is footprint-stretched; gable/wing fenestration largely invented. Features 3.5 — belt course, shutters, dormers, end chimneys and steps captured. Materials 3.5 — brick palette/texture and dark composition roof plausible; frame wing not clearly differentiated as frame/white. Footprint 2.0 — 230.8 m2 outline likely merges an east addition/outbuilding with the house. Regularity: bays regular in isolation, overall silhouette too long/low versus photo.
Identity: Building confident by exact name/distance/form, but footprint is a merged complex outline and subsidiary extent is unsure.

## Re-judge NR26 — stage 5 (independent, did not sculpt/fix)
Re-judge scores: 4.0/3.5/4.0/4.0/3.0 = 3.7
Verdict: PASS
Largest discrepancy: Paired windows invented on both gable ends, where Photo p.1 shows a largely blank east gable and the text notes sealed parlor end windows; wing form/fenestration also inferred.
footprintProblem: merged
Justification: candidate.gltf verified byte-identical to rounds/stage-5.gltf (cmp) and rendered fresh; compared with cache-NC32 nomination text/photos and prior NJ31 HELD 2.9. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Massing 4.0 — main block shrunk from 21.1 m merged strip to documented 48x18 ft two-and-a-half-story brick form, compact silhouette with three dormers/end chimneys as in Photo p.1, subordinate two-story north frame wing; no stretched-bay regression. Openings 3.5 — regular five-bay centre-door south front at documented spacing, three gabled dormers and shutters; gable/wing fenestration partly invented. Features 4.0 — two-course belt course, foundation line, dormers, end chimneys, shutters and entry steps present; invented rear door removed. Materials 4.0 — scored from sculpt.py palette/texture, not flat render: red-brown brick WALL [0.52,0.34,0.27] with brick texture, dark composition roof [0.36,0.36,0.38], frame wing now differentiated in trim/white. Footprint 3.0 — centred on footprint with south front plane kept and documented size restored, but merged outline extent remains unfilled.
Identity: High confidence — exact Overture name 'Hill Island Farm', distance/form/photo/text converge; merged footprint extent not trusted.
