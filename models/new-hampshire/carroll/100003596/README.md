---
nrhp_ref: '100003596'
name: Pickering House
state: new-hampshire
county: carroll
city: Wolfeboro
address: 116 S. Main St.
gers_id: a522e581-1725-4f16-af8c-4375eb9fbe40
overture_version: 2
status: finished
held_reason: null
lon: -71.20894780714285
lat: 43.584718942857144
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003596.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003596.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003596
sculpt: sculpt.py
anchor:
  lon: -71.20894780714285
  lat: 43.584718942857144
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000a44ba4d961cd51c0c2d19f47d6ca454021c610a562cd51c074345882d6ca4540d311c0cd62cd51c0e757ce39d3ca454005b9d5bd5fcd51c00b1a44b5d2ca45404c68379f5fcd51c01ba19fa9d7ca45401d77a5c05dcd51c0c16f438cd7ca45401d77a5c05dcd51c06e57433dd8ca4540dda7f45d5bcd51c0bbf48a02d8ca4540720ba7165bcd51c02a28fb9ddcca45407d3ac3795dcd51c0ca7be6f6dcca4540298183ac5dcd51c04f4ccdd4daca4540697baaf960cd51c04f4ccdd4daca45401cc7592261cd51c0eb4a15d6d7ca4540ecfa05bb61cd51c09219b9b8d7ca4540a44ba4d961cd51c0c2d19f47d6ca4540
  bbox:
  - -71.2091555
  - 43.5845553
  - -71.2086846
  - 43.5848683
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 12766158-ec8c-48ff-82f5-e11f3783d6e5
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003596 — Pickering House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, HELD fix round).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+embedded photos/figures (Photos PDF not digitized))

ca1813 Federal tavern/house complex, 4 components in one footprint: main 2.5-story 5x3-bay clapboard block south, high granite foundation, gable roof two interior brick end chimneys, 1870s 1-story Italianate porch wrapping S/E/W with square chamfered columns/scroll brackets, center double door, 5 regularly spaced 2/2 sash above porch; ca1843 2-story rear ell north flush east; ca1870 2.5-story NE ell parallel to main with intersecting-gable pediment + double-arch Italianate window south slope, enclosed former porch band of 5 windows; ca1813 3x5-bay gable-front bank barn NE, standing-seam metal roof, large sliding double doors + 48-lite transom south, closed pediment 3 windows + fanlight, 6/6 sash, 2017 lean-tos E/W. Embedded historic photos/figures viewed.

## Match decision

confident: a522e581-1725-4f16-af8c-4375eb9fbe40 v2 score 90.0 dist 0.0m area 584.7m2 name=None evidence=['point-in-footprint', 'dist 0.0m']. Overture release 2026-12-16.0.
Anchor = primary footprint ring vertex-mean (-71.20894780714285, 43.584718942857144), never the NRHP point [-71.20910126999996, 43.58459160900003].


## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, porches/porticoes, chimneys, dormers, signs (lettering not modelled), steps/rails as documented.
5. Stage-5 fix (judge HELD 3.40, largest discrepancy: flat-slab wraparound porch, dormer-like NE pediment): porch opened up - sloped shed roofs S/W/E on regular columns (2.5-3m rhythm) with scroll brackets and rails, solid slabs removed; NE ell pediment replaced by true intersecting cross-gable with double-arch window; barn west lean-to added on its north segment only (NE ell blocks the rest), ell now overlaps barn wall. Regular sash rhythm unchanged.

Heights eave 6.8 m / total 9.4 m. Eave 6.8m/total 9.4m main (barn ridge 10.2m) from 2.5-story form + photos.
Mapillary: not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 100003596 Pickering House
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Open up wraparound porch (flat slabs now) and differentiate NE ell intersecting gable
footprintProblem: complex
Four-component complex (main, rear ell, NE ell, bank barn) with 5-bay main, barn sliding doors/transom and end chimneys.
Porch wrapping S/E/W is flat slabs with sparse columns, not Italianate porch with scroll brackets.
NE ell pediment is a dormer-like element; barn lean-tos only east. Single merged footprint limits fit.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: NE ell/barn junction still crowded inside single merged footprint
footprintProblem: complex
Wraparound porch is now open sloped shed roofs on regular columns with brackets/rails, not flat slabs; NE ell has a true intersecting cross-gable with double-arch window.
Barn west lean-to added; regular sash rhythm kept, no over-complication. Improvement +0.20 over prior 3.40.
