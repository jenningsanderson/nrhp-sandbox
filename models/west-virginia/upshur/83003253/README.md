---
nrhp_ref: '83003253'
name: Agnes Howard Hall
state: west-virginia
county: upshur
city: Buckhannon
address: West Virginia Wesleyan College Campus
gers_id: 13347163-8024-4f46-8838-875405d461b0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.22007922499999
lat: 38.98934648333333
eave_height_m: 13.5
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003253
anchor:
  lon: -80.22007922499999
  lat: 38.98934648333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000549a8356160e54c01bfff455a87e43409bd31ba4160e54c0cec3094ca77e43409bd07f6a170e54c051fe49d7a77e43402e426788190e54c09062258ba07e43401d4aa3b8190e54c073350de59f7e434007037404150e54c0925a28999c7e4340df307667120e54c093043cc49a7e4340158f8b6a110e54c0a391cf2b9e7e434048348122160e54c042ab387aa17e4340780371c3140e54c0348fb234a67e434090b86c19150e54c010711871a67e43402b3817da140e54c03904334ba77e4340549a8356160e54c01bfff455a87e4340
  bbox:
  - -80.2203199
  - 38.9890981
  - -80.219813
  - 38.9895122
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003253 — Agnes Howard Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, fix round after stage-4 judge, pending re-judge).

## Evidence

4-story red-brick women's residence hall 1895 + 1929 addition, sandstone trim/basement, Victorian eclectic/Italianate, 3 tower caps, multiple hip roofs, arcaded bays, blind arches top story, belt courses, expansive modillion eaves, concrete-brick roofed front porch, Meade St entrance. Photo: 4-story brick block, arched ground openings, tower bay left, regular sash grid.

## Match decision

Name-sim 0.94 dist 6.4 m score 57.1, 822 m2 L footprint = original + addition merged (flagged); two wings modelled.
Anchor = footprint ring vertex-mean (-80.22007922499999, 38.98934648333333),
never the NRHP point [-80.21996469599998, 38.98948465800004]. Footprint 821.5 m2,
dist 6.4 m, score 57.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Anges Howard Hall. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 13.5 m, total 17.5 m from nomination
description + photo proportion; Overture height 8.839031219482422 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix round (WV4a HELD)

Applied JUDGE.md fix instructions: oversized ground slab removed (sandstone basement walls/watertable only), raised defined tower caps, separated hip roofs, readable roofed porch + arched entrance, arcaded ground bays, blind-arch top story, belt courses both wings, modillion brackets, inner-L/east/south elevations populated. `rounds/stage-5.gltf` = `candidate.gltf`; render `rounds/render-stage-5.png`. Status remains held pending independent re-judge; sculptor did not self-judge.

## Judge reviews

# JUDGE — 83003253 Agnes Howard Hall

Independent judge (did not sculpt). Evidence: cache-wv4 Section 7 (4-story red-brick residence hall 1895 + 1929 addition, sandstone trim/basement, Victorian eclectic/Italianate, three tower caps, multiple hip roofs, arcaded bays, blind arches top story, belt courses, modillion eaves, roofed front porch), photo (4-story brick block, arched ground openings, tower bay, regular sash grid, arched entrance), render-83003253.png inspected; geometry not edited.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | L-shaped 4-story wings and hip roofs present; roofs merge into one dark slab, tower caps token, huge blank ground plane dominates render. |
| Openings/bays | 3.0 | Regular sash grid present; arcaded/blind-arch top story and arched ground openings not legible, front entrance/porch not readable. |
| Features | 2.5 | Belt-course lines only; modillion eaves, scroll panels, concrete-brick porch and three tower caps under-modelled. |
| Materials/color | 3.5 | Red brick and dark shingle roof correct; sandstone trim/basement barely distinct. |
| Footprint fit | 3.0 | Name-similarity match, 821.5 m2 L footprint merges original and addition; two wings modelled, courtyard/ground plane oversized. |

Final scores: 3.0/3.0/2.5/3.5/3.0 = 3.00
Verdict: HELD
Largest discrepancy: The documented Italianate identity — three tower caps, arcaded bays, blind arches and roofed front porch — is token, leaving a plain brick L-block under a single dark roof.

Specific fix instructions:
- Raise/define three tower caps and separate multiple hip roofs; shrink ground plane to footprint.
- Add readable front porch/arched entrance, arcaded ground bays, blind arches top story, sandstone belt courses and modillion eave.
- Regression/detail pass: sash grid regular, no irregular-window regression; tower caps are caps, not spires. No prior judged round.

footprintProblem: merged L footprint — 821.5 m2 original plus 1929 addition, anchor unverified

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv4 nomination Section 7/photos, rounds/render-stage-5.png. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (4-story L wings, three raised tower caps and separated hips now read, roofs still merge into a dark slab); Openings/bays 3.5 (regular sash grid, arcaded ground bays and blind-arch top story present but small/token); Features 3.5 (roofed porch/arched entrance, belt courses and modillion brackets readable, scroll panels token); Materials/color 3.5 (red brick/dark shingle correct, sandstone trim/basement now distinct but low contrast); Footprint fit 3.0 (821.5 m2 L merges original and 1929 addition, ground slab removed). Regression: sash grid regular, tower caps are caps not spires.

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Multiple hip roofs still merge into one dark slab and arcaded/blind-arch detail is token at render scale.
footprintProblem: merged L footprint — 821.5 m2 original plus 1929 addition, anchor unverified
