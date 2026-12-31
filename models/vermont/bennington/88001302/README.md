---
nrhp_ref: '88001302'
name: Henry, William, House
state: vermont
county: Bennington
city: Bennington
address: River Rd.
gers_id: 3bd2753b-18b5-423f-bdc9-c23e00810fce
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Documented-size
  main/north/rear masses and the 2-story front porch on monumental posts with upper deck/rail under the
  shallower east slope fix the stage-3 oversize/1-story-porch discrepancy; still held because the oversize
  593m2 merged footprint does not root the documented house, porch deck/roof read as thin slabs on oversize
  posts, a chimney reads detached/oversize in the render, and sash remain plain rectangles.
lon: -73.25529235
lat: 42.9084047
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001302.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001302.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001302
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Documented-size
    main/north/rear masses and the 2-story front porch on monumental posts with upper deck/rail under
    the shallower east slope fix the stage-3 oversize/1-story-porch discrepancy; still held because the
    oversize 593m2 merged footprint does not root the documented house, porch deck/roof read as thin slabs
    on oversize posts, a chimney reads detached/oversize in the render, and sash remain plain rectangles.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
footprint_problem: oversize rectangular footprint (593m2, 25.7x22.9m) merges house, porch and additions
  and may include adjacent outbuilding; masses inset within it; Overture height 4.7m disagrees
sculpt: sculpt.py
anchor:
  lon: -73.25529235
  lat: 42.9084047
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000008477f1e595052c0572f75464a74454061bdf671595052c0dd11047e43744540642e5f4d545052c007d968ef4274454076f810f9535052c081f6d9b74974454008477f1e595052c0572f75464a744540
  bbox:
  - -73.2554593
  - 42.9082927
  - -73.2551253
  - 42.9085167
publishable: false
---

# 88001302 — Henry, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 ce94e58ad14fbc8c311da74470d13b5d), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1769 5-bay centre-hall main block 38ft8 x 29ft4, 2.5-story wood frame clapboard on fieldstone, 12/12 first-floor and 6/6 second-floor sash (Sec.7).
- c.1797 projecting 3-bay north section and shallower east roof slope framing 2-story front porch on monumental posts; 1-story shed-roof rear addition west; ballroom above.

## Match decision

matched score 67.0, 3.0m, polygon-overlap 1.00 on River Rd. Footprint problem: oversize rectangular footprint (593m2, 25.7x22.9m) merges house, porch and additions and may include adjacent outbuilding; masses inset within it; Overture height 4.7m disagrees.
Anchor = footprint ring vertex-mean (-73.25529235, 42.9084047), never the NRHP point.
Eave 7.0m, total 10.2m; Overture height 4.7.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3.0,
openings_bays 3.0, features 2.5, materials_color 3.5,
footprint_fit 2.5). Largest discrepancy: Masses inset in the oversize 593m2 merged footprint remain oversize (main ~13.4x14.7m vs documented 38ft8x29ft4); the signature 2-story front porch on monumental posts under the shallower east roof slope is a 1-story flat box on thin columns.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Masses shrunk inside the oversize merged footprint to the documented size (main block 8.9x11.8m = 29ft4x38ft8, north section and rear shed addition likewise reduced and in wall material, not trim), and the 1-story flat porch box replaced by the signature 2-story front porch: monumental posts through both storeys, upper deck and rail, under the shallower east roof slope; fieldstone foundation band and resized sash added.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 ce94e58ad14fbc8c311da74470d13b5d). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
