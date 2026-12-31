---
nrhp_ref: '86003085'
name: Dixon, S. P., Farm
state: delaware
county: new_castle
city: Newark
address: Wooddale and Brackenville Rds.
gers_id: 0c943e2e-b72e-4061-8ac0-25bb477dda15
overture_version: 2
status: finished
lon: -75.65741166000001
lat: 39.79556936
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003085
anchor:
  lon: -75.65741166000001
  lat: 39.79556936
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d9e66b3b12ea52c0ebeef08dd7e543406034d02115ea52c0bc9e9e2dd6e543401327f73b14ea52c0b8d969b5d1e54340c279275511ea52c07ce99216d3e54340d9e66b3b12ea52c0ebeef08dd7e54340
  bbox:
  - -75.6575398
  - 39.7954623
  - -75.6573079
  - 39.7956407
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

# 86003085 — Dixon, S. P., Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7 + Photos 19-20 (dwelling, not modelled),21 (barn from northwest) viewed. Farm: house+springhouse+barn, all contributing; modelled building is the barn: 'circa 1830 ... tri-level, or double decker, building with frame upper level walls and stone lower and middle level walls. The upper level is sided with board and batten. The barn plan includes a small, incorporated straw shed on the northeast elevation. The upper level is entered via a steep, artificial ramp extending from the road to the center bay double doors... Flanking the barn doors and the ramp are ... braced frame corn cribs.' 'three doorways, with half round arches composed of fieldstone voussoirs, are on the northwest gable end'; wagon entrance on southeast wall beneath straw shed; modern shed shop NE long wall and two-level shed addition SE gable (not separately footprinted). Photo 21: pale vertical-board upper walls, stone base, dark gable roof, elevated slatted corn crib on SW front.

Match decision: REASSIGNED from top candidate: top 981a3335 (score 90.0, point-in-footprint, 49.4 m2, class garage) rejected by size/class as a garage/outbuilding, not a principal contributing building. Chosen second candidate, Overture name 'S.P. Dixon Farm', class barn, 253.2 m2 square plan fitting tri-level barn+incorporated straw shed. House (~125-129 m2 candidates) and springhouse (61.0 m2 named candidate east) are other contributing buildings, not modelled (complex rule). Identity confident for barn.
Chosen GERS 0c943e2e-b72e-4061-8ac0-25bb477dda15 v2, score 48.5, dist 9.4 m,
area 253.2 m2, Overture height 5.290054798126221, name 'S.P. Dixon Farm', class 'barn',
evidence ['dist 9.4m', "name-sim 0.71 'S.P. Dixon Farm'"]. NRHP point [-75.65735567399997, 39.79572538000008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.65741166000001, 39.79556936), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: Tri-level bank barn: stone lower/middle levels, board-and-batten upper, gable roof ridge NW-SE, incorporated NE straw-shed strip under lower shed roof, SW ramp to centre double doors flanked by elevated slatted corn cribs, three arched NW gable doors.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (board), trim bands,
   battens/quoins/cupolas/porch as documented; lettering not modelled.

Heights: eave 7.6 m, total 10.8 m. Eave 7.6/ridge 10.8 m from Photo 21 proportions over 3.6 m stone levels; Overture height 5.29 m is below eave, not used as total.
Uncertainties: Straw-shed strip width, corn-crib size/position and ramp are inferred from text+Photo 21 and project beyond footprint as documented; NE shop/SE addition not separately modelled; house/springhouse excluded.

Stage-5 fix (fixer NF33, judge NJ30 HELD 3.3): largest discrepancy was stone lower/middle levels in fixed cream trim. ACCENT redefined to dark fieldstone (0.42,0.38,0.33); main barn + straw-shed stone bases, stepped ramp and corn-crib columns now mat='accent' instead of cream trim, so pale board-and-batten upper level reads over dark stone as in Photo 21. Render checked (cache-NC29/render-stage5-86003085.png): tri-level material split now correct, no geometry/opening changes. candidate.gltf copied byte-equal to rounds/stage-5.gltf (cmp OK).

## Judge reviews

# Judge — 86003085

Final scores: 3.5/3.5/3.5/2.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Stone lower/middle levels rendered in fixed cream trim palette, not dark fieldstone, so the tri-level material split reads inverted/pale.
footprintProblem: none

Massing/roof 3.5: tri-level gable barn, NE incorporated straw-shed strip, SW ramp and flanking elevated corn cribs all present; roof pitch a little shallow and ramp is solid stepped blocks rather than earthen. Openings/bays 3.5: centre SW double doors, three arched NW gable doorways and SE wagon entrance match text; loft/stable openings partly inferred. Features 3.5: slatted corn cribs and battens read well, modern NE shop/SE addition omitted. Materials/color 2.5: pale board-and-batten upper wall (WALL 0.72,0.70,0.65, board texture) and dark roof are right, but stone levels use mat='trim' fixed cream (0.88,0.83,0.72) instead of fieldstone. Footprint fit 3.5: main+straw shed fills the 253 m2 square footprint; corn cribs/ramp project SW beyond it as documented in text/photo.

Identity: confident — chosen footprint is Overture-named 'S.P. Dixon Farm', class barn; modelled building is the contributing barn (Photo 21), not house/springhouse. Separate critical judge, did not sculpt; candidate rendered and compared with cache-NC29 Photos 19-21 and Section 7.

## Re-judge NR27 (stage-5, independent; did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Stone lower+middle levels compressed into one 3.6 m dark band and ramp is solid stepped blocks; documented NE shop/SE two-level addition omitted.
footprintProblem: none

candidate.gltf verified byte-identical to rounds/stage-5.gltf (cmp OK) and rendered; compared with cache-NC29 Photo 21/Section 7 and prior JUDGE.md (3.5/3.5/3.5/2.5/3.5 HELD). Stage-5 fix verified in sculpt.py/glTF materials, not just render: ACCENT=[0.42,0.38,0.33] dark fieldstone now on main/straw-shed stone bases, ramp and corn-crib columns, under pale board-texture WALL=[0.72,0.70,0.65] upper level and dark ROOF=[0.28,0.26,0.24] — tri-level material split now reads as Photo 21, so materials 2.5→3.5. Massing/roof 3.5, openings/bays 3.5 (centre SW double doors, three arched NW gable doorways, SE wagon entrance), features 3.5 (slatted elevated corn cribs, battens), footprint 3.5 (main+straw shed fills 253 m2 footprint; cribs/ramp project SW as documented) unchanged. No regression: geometry/openings untouched by the palette fix, stage-3 vs stage-5 render differs only in stone colour. Identity: confident — Overture-named 'S.P. Dixon Farm', class barn; modelled contributing barn, not house/springhouse.
