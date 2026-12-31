---
nrhp_ref: '94000191'
name: Jenks Tavern
state: vermont
county: Bennington
city: Rupert
address: Jct. of Dorset West Rd. and VT 315
gers_id: fb6ed2f3-79dd-4f41-9a1c-27b6319b77e6
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Narrowing to the
  documented 39ft width with resized roof/bands/porches, enclosed gable-end chimney pair, upper-porch
  rail and ballroom gable windows fixes the stage-3 oversize/chimney discrepancy with upper/lower porches
  and blue weatherboard retained in the sculpt; still held because identity remains an assumptive exact-name
  match 91.8m from the NRHP point, sash are oversize plain rectangles, and porches are barely readable
  from the render viewpoint.
lon: -73.12465995
lat: 43.272219899999996
eave_height_m: 8.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000191
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Narrowing to the
    documented 39ft width with resized roof/bands/porches, enclosed gable-end chimney pair, upper-porch
    rail and ballroom gable windows fixes the stage-3 oversize/chimney discrepancy with upper/lower porches
    and blue weatherboard retained in the sculpt; still held because identity remains an assumptive exact-name
    match 91.8m from the NRHP point, sash are oversize plain rectangles, and porches are barely readable
    from the render viewpoint.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: none; attached barn excluded
sculpt: sculpt.py
anchor:
  lon: -73.12465995
  lat: 43.272219899999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003e6f74dffb4752c090550042daa24540a90e5e60fb4752c0047fae6cd5a245403fc0fffbf84752c0757c0ff2d5a24540d420167bf94752c0015361c7daa245403e6f74dffb4752c090550042daa24540
  bbox:
  - -73.1247481
  - 43.2721382
  - -73.1245718
  - 43.2723016
publishable: false
---

# 94000191 — Jenks Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 04078e55aa7abc969e56edb0a23f9b7e), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- Early-19th-century Federal tavern, 2.5-story (39ft wide x 37ft deep, 3 stories with gable ends), blue-painted weatherboard, slate roof, upper/lower front porches (Sec.7).
- First/second floors 3-bay centre-hall, third-floor ballroom; 12/12 sash; two enclosed chimneys; later barn attached NE corner (not in footprint).

## Match decision

assumptive named match: 'Jenks Tavern' exact name 91.8m from NRHP point, score 25.0; nearer unnamed candidate rejected. Footprint problem: none; attached barn excluded.
Anchor = footprint ring vertex-mean (-73.12465995, 43.272219899999996), never the NRHP point.
Eave 8.2m, total 11.0m; Overture height 9.2.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.20/5** (massing_roof 3.5,
openings_bays 3.0, features 3.0, materials_color 3.5,
footprint_fit 3.0). Largest discrepancy: Upper/lower front porches and blue weatherboard read, but block is 15.2m wide vs documented 39ft (11.9m), chimneys sit centre/offset rather than enclosed pair positions, and identity is an assumptive exact-name match 91.8m from the NRHP point.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Block narrowed from 15.2m to the documented 39ft (11.9m) width with roof, bands and both front porches resized to match, chimneys moved from centre/offset to the enclosed pair positions in the gable ends and raised, upper-porch rail added, and ballroom gable windows added. Identity remains the flagged assumptive exact-name match.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 04078e55aa7abc969e56edb0a23f9b7e). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
