---
nrhp_ref: '73000186'
name: First Congregational Church of Bennington
state: vermont
county: Bennington
city: Bennington
address: Monument Ave.
gers_id: c63a1347-8caf-43ef-8e6a-dcf482fd6ec9
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Three-stage tower
  with dome/weathervane, quoins, rounded apse and pedimented vestibule now read against photos 1/3. Remaining:
  belfry/lantern stages are solid-ish with no legible eight-column opening, Palladian stage windows or
  oval lantern windows, vestibule shows one door not three round-headed doors with Palladian window above,
  and two-tier side windows are oversize hourglass shapes.'
lon: -73.21270985
lat: 42.883471175
eave_height_m: 8.4
total_height_m: 23.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000186.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000186.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000186
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Three-stage tower
    with dome/weathervane, quoins, rounded apse and pedimented vestibule now read against photos 1/3.
    Remaining: belfry/lantern stages are solid-ish with no legible eight-column opening, Palladian stage
    windows or oval lantern windows, vestibule shows one door not three round-headed doors with Palladian
    window above, and two-tier side windows are oversize hourglass shapes.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: rectangular footprint merges vestibule and apse into main rectangle; Overture height
  6.2m is not the tower height
sculpt: sculpt.py
anchor:
  lon: -73.21270985
  lat: 42.883471175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005d1cf0549b4d52c0a678019b18714540086bad799f4d52c0d02bf9331771454061889cbe9e4d52c0917c259012714540b739df999a4d52c0d20957f6137145405d1cf0549b4d52c0a678019b18714540
  bbox:
  - -73.2128586
  - 42.883379
  - -73.2125611
  - 42.8835634
publishable: false
---

# 73000186 — First Congregational Church of Bennington

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 33c59785be38577aa54a21a963ba0dae), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1804-05 Federal frame church: large rectangular 2-story clapboard structure, wood quoins, projecting pedimented 2-story vestibule with three round-headed doors (Sec.7).
- Three-stage tower from gable roof: Palladian windows, balustrade, open belfry of eight columns, octagonal cupola/lantern with oval windows, dome and weathervane; two-tier windows, upper round-headed; east apse 1864.

## Match decision

matched score 59.6, 5.4m, exact name. Footprint problem: rectangular footprint merges vestibule and apse into main rectangle; Overture height 6.2m is not the tower height.
Anchor = footprint ring vertex-mean (-73.21270985, 42.883471175), never the NRHP point.
Eave 8.4m, total 23.0m; Overture height 6.196542739868164.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3,
openings_bays 2.5, features 2.5, materials_color 3.5,
footprint_fit 3). Largest discrepancy: Three-stage tower collapses to a plain shaft with open stick belfry and conical spire instead of Palladian stage, balustrade, eight-column belfry, octagonal cupola/lantern with oval windows, dome and weathervane; pedimented vestibule with three round-headed doors and Palladian window is a blank box, two-tier round-headed windows are irregular black shapes, apse is squared.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Vestibule made a pedimented two-story entrance porch with three round-headed doors, Palladian window above and tympanum semi-circular window; wood quoins at the main corners. Tower rebuilt in three readable stages: Palladian windows on each face of stage 1, balustrade, thickened eight-column open belfry with entablature, octagonal lantern with oval windows, and a tiered dome with weathervane replacing the conical spire. East apse rounded with a Palladian window; two-tier side windows regularised, upper tier round-headed.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 33c59785be38577aa54a21a963ba0dae). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
