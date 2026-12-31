---
nrhp_ref: '88002230'
name: Hard, Zera, House
state: vermont
county: Bennington
city: Manchester
address: River Rd.
gers_id: 9455afa4-55d6-4f6c-8952-416ee1732257
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Separated rear addition,
  lower near-flat-roof south ell in wall material, semi-elliptical pediment window, Doric capitals/fluting,
  dark shutters and ell windows fix the stage-3 ell/pediment discrepancy with the full portico retained;
  still held because the south ell is a large largely blank mass, shutter fragments render detached at
  the ell edge, main-block length/plan remain footprint-merged, and sash/portico detail is plain.
lon: -73.08161403125
lat: 43.13027670625
eave_height_m: 7.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002230.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002230.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002230
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Separated rear
    addition, lower near-flat-roof south ell in wall material, semi-elliptical pediment window, Doric
    capitals/fluting, dark shutters and ell windows fix the stage-3 ell/pediment discrepancy with the
    full portico retained; still held because the south ell is a large largely blank mass, shutter fragments
    render detached at the ell edge, main-block length/plan remain footprint-merged, and sash/portico
    detail is plain.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: footprint merges main block, ell and additions; Soper-Hard Cape across River Rd not
  modelled
sculpt: sculpt.py
anchor:
  lon: -73.08161403125
  lat: 43.13027670625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000005498adab384552c076fd82ddb0904540b2f336363b4552c03a5563aeb190454094089e8c3b4552c0e271f673af904540065152bb3a4552c0cad30330af90454011fc6f253b4552c06c335f6fac9045407dfa19283a4552c072dc291dac904540181b04673a4552c07fec3f7caa904540019a52a8384552c014f4cdeca9904540c50bd8c4384552c0afd2382fa9904540dd2230d6374552c0c7b8e2e2a8904540137ea99f374552c085c31c4eaa904540a826778e374552c008461449aa904540b4d43032374552c0ddd49bacac904540605d7061384552c04ea4ea0dad9045409673cef4374552c0657e24dbaf904540e3699ec8384552c07c1c171fb09045405498adab384552c076fd82ddb0904540
  bbox:
  - -73.0817596
  - 43.130154
  - -73.0814939
  - 43.1304224
publishable: false
---

# 88002230 — Hard, Zera, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 8f46467db9bcb671e68d14b53b3ba7ba), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- c.1840 Greek Revival farmhouse: 2.5-story main block, gable end west to road, 3-bay front with sidehall entrance in southern bay, 6/6 sash with dark-green shutters, grey slate roof (Sec.7).
- Attic story set forward over full portico on four slender fluted Doric columns, pediment with semi-elliptical window; lower south ell (raised c.1880, near-flat roof) and rear additions; T-plan.

## Match decision

matched score 106.2, point-in-footprint, name 'Hard Farm Homestead'. Footprint problem: footprint merges main block, ell and additions; Soper-Hard Cape across River Rd not modelled.
Anchor = footprint ring vertex-mean (-73.08161403125, 43.13027670625), never the NRHP point.
Eave 7.6m, total 10.4m; Overture height 8.5.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.10/5** (massing_roof 3.0,
openings_bays 3.0, features 3.0, materials_color 3.5,
footprint_fit 3.0). Largest discrepancy: Full portico on four columns reads, but main block is ~20.3m long, south ell is an overlapping trim inset rather than a lower near-flat-roofed ell, and the semi-elliptical pediment window, fluted Doric detail and dark-green shutters are absent.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Main block shortened from ~20.3m by separating the lower rear addition under its own shed roof, south ell rebuilt as a lower wall-material ell with a near-flat shed roof (not an overlapping trim inset), semi-elliptical pediment window added in the portico gable, Doric capitals and fluting on the four portico columns, dark shutters flanking the front sash, and ell windows added.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 8f46467db9bcb671e68d14b53b3ba7ba). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
