---
nrhp_ref: '100004415'
name: New England Masonic Charitable Institute
state: new-hampshire
county: carroll
city: Effingham
address: 30 Town House Rd.
gers_id: 06a73938-e264-4c7a-9e01-8dd28f3c1b2d
overture_version: 2
status: finished
held_reason: null
lon: -71.0115095
lat: 43.7395645
eave_height_m: 7.8
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004415
sculpt: sculpt.py
anchor:
  lon: -71.0115095
  lat: 43.7395645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cf937c36bcc051c0fd5b131ca8de454047b30d37bbc051c056116e32aade45404d593cabbbc051c0915731a6aade454071a884ccbac051c03dafc277acde454046dbe7e7bcc051c07d224f92aede45406ec4ee96bfc051c0fd6f80f4a8de4540814fbd7fbdc051c0a5ba25dea6de4540bdf7dcaebcc051c021600894a8de4540cf937c36bcc051c0fd5b131ca8de4540
  bbox:
  - -71.0116937
  - 43.7394674
  - -71.0114013
  - 43.7397025
publishable: true
footprint_problem: unsure-match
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

# 100004415 — New England Masonic Charitable Institute

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, HELD fix round).
Status held: assumptive match identity_held: nearest footprint 9.8m, score 30.2 (<34), named Effingham Public Library which nomination states occupies first floor; 5x3-bay size/projection converge; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+embedded photos (Photos PDF not digitized))

1858 Italianate hall 2.5-story 5x3 bays, timber frame clapboard, granite pier/brick-infill foundation, heavy corner quoins, asphalt roof, widely projecting boxed eaves paired scroll brackets, wide gable returns, 2.5-story full-height entrance vestibule/stair tower projecting center SE facade (v=-) with heavy bracketed flat entrance hood + railing, double doors 10-light transom/sidelights, regular 6/6 sash hood moldings/bracketed sills/louvered shutters, paired 4/4 attic gable windows, 3-stage bell tower: plank base, square tower Masonic seal SE/clock NE+NW, belt course, upper square windows, bracket cornice, open octagonal belfry posts/scroll arches/bell/weathervane. First floor is Effingham Public Library (candidate name). Embedded photos viewed: white, dark shutters/roof.

## Match decision

assumptive: 06a73938-e264-4c7a-9e01-8dd28f3c1b2d v2 score 30.2 dist 9.8m area 312.1m2 name=Effingham Public Library evidence=['dist 9.8m']. Overture release 2026-12-16.0.
Anchor = primary footprint ring vertex-mean (-71.0115095, 43.7395645), never the NRHP point [-71.01135502999995, 43.73948867400003].


## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 55°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, porches/porticoes, chimneys, dormers, signs (lettering not modelled), steps/rails as documented.
5. Stage-5 fix (judge HELD 3.40, largest discrepancy: wide flat pyramid belfry cap): belfry rebuilt open and octagonal - 8 posts on a circle, octagonal base/cornice plates, scroll-arch frames on four faces, bell visible inside, steep octagonal cap + weathervane; clock discs added on NE/SW tower faces, heavy corner quoins added. Regular 6/6 rhythm unchanged.

Heights eave 7.8 m / total 16.5 m. Eave 7.8m/total 16.5m belfry roof (weathervane 17.4m) from 2.5-story + 3-stage tower form/photos.
Mapillary: not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 100004415 New England Masonic Charitable Institute
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Make belfry open octagonal with scroll arches instead of wide flat pyramid cap
footprintProblem: unsure-match
Identity scrutiny: footprint named Effingham Public Library, which nomination places on first floor; 5x3-bay size and center projection converge, so match accepted provisionally.
Regular 6/6 rhythm, vestibule, hood/railing and paired attic windows match; heavy quoins/bracketed eaves only partly shown.
Belfry cap is an oversized flat pyramid; clock/seal faces simplified to discs/windows.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Corner quoins over-protrude as stacked blocks; soften to flush quoining
footprintProblem: unsure-match
Open octagonal belfry with posts, scroll arches, visible bell, steep cap and weathervane replaces the wide flat pyramid; clock discs and quoins added.
Regular 6/6 rhythm unchanged; Effingham Public Library identity convergence accepted provisionally as before. Improvement +0.20 over prior 3.40.
