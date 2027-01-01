---
nrhp_ref: '75001885'
name: Snyder, Noah, Farm
state: west-virginia
county: grant
city: Lahmansville
address: 1.5 mi. S of Lahmansville on Rte. 5
gers_id: 6abf9926-af06-4703-a752-de4010107312
overture_version: 4
status: finished
held_reason: null
lon: -79.098745
lat: 39.10996431666667
eave_height_m: 5.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001885.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001885.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001885
anchor:
  lon: -79.098745
  lat: 39.10996431666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001239d8f651c653c09795815e138e4340663d6b6d50c653c0de89fe75138e434089b7297950c653c0cba20b45158e43409a5e622c53c653c0ba371a1b158e4340f34aa31353c653c092de814b118e43408f9fd7e951c653c0c7951f5d118e43401239d8f651c653c09795815e138e4340
  bbox:
  - -79.0988265
  - 39.1099028
  - -79.0986589
  - 39.1100241
publishable: true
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
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001885 — Snyder, Noah, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, fix round after stage-4 judge, pending re-judge).

## Evidence

Three log units joined c.1870 in L plan, weatherboarded, metal roof: 2-story original 4-room unit (central door, window each side, repeated above; south stone chimney), slightly lower 2-room Cooplinger section (north brick chimney), 1-story-plus-loft kitchen ell (west-gable brick chimney), porch inside ell. Photos: white clapboard, standing-seam metal gables, tall chimneys, shed porch.

## Match decision

Dist 0.2 m score 39.8, 128 m2 L footprint matches joined house; outbuildings of farm not in footprint, not modelled.
Anchor = footprint ring vertex-mean (-79.098745, 39.10996431666667),
never the NRHP point [-79.09871541599995, 39.10996503700005]. Footprint 128.5 m2,
dist 0.2 m, score 39.8, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 8.2 m from nomination
description + photo proportion; Overture height 4.696102619171143 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix round (WV4a HELD)

Applied JUDGE.md fix instructions: cleaner stepped gable junctions (reduced overhangs, per-unit eave bands/corner boards, kitchen ell lowest), central door + window each side repeated above incl. centre, stone (light, coursed) vs brick (dark) chimneys. `rounds/stage-5.gltf` = `candidate.gltf`; render `rounds/render-stage-5.png`. Status remains held pending independent re-judge; sculptor did not self-judge.

## Judge reviews

# JUDGE — 75001885 Snyder, Noah, Farm

Independent judge (did not sculpt). Evidence: cache-wv4 Section 7 (three log units joined c.1870 in L plan, weatherboarded, metal roof; 2-story original with central door/window each side repeated above and south stone chimney, slightly lower Cooplinger section with north brick chimney, 1-story-plus-loft kitchen ell with west-gable brick chimney, porch inside ell), photos sheet (white clapboard, standing-seam metal gables, tall chimneys, shed porch), render-75001885.png inspected; geometry not edited.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | L plan, stepped unit heights and ell porch read; intersecting metal gables are messy and kitchen/main roof junction over-complex. |
| Openings/bays | 3.0 | Sparse sash present; central-door/window-each-side rhythm of original unit not clearly legible on all elevations. |
| Features | 3.5 | Three tall chimneys and inner-ell porch present; chimney material distinction (stone south vs brick others) weak. |
| Materials/color | 3.5 | White weatherboard and grey metal roof correct. |
| Footprint fit | 3.5 | 128.5 m2 L footprint matches joined house at 0.2 m; farm outbuildings correctly excluded. |

Final scores: 3.5/3.0/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Roof intersections between the three joined units are tangled and the original unit's symmetric door/window rhythm is not cleanly readable.

Specific fix instructions:
- Simplify/clean the three gable intersections while keeping stepped heights; keep kitchen ell lower.
- Make original-unit central door with one window each side, repeated above, explicit; differentiate stone vs brick chimneys.
- Regression/detail pass: openings regular, no irregular-window regression; chimney silhouette correct. No prior judged round.

footprintProblem: none for house (128.5 m2 L matches); farm outbuildings outside footprint, not modelled

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv4 nomination Section 7/photos, rounds/render-stage-5.png. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (L plan, three stepped units, kitchen ell lowest and inner-ell porch read; gable junctions cleaner but still busy); Openings/bays 3.5 (original central door with window each side repeated above now explicit, sparse sash elsewhere per evidence); Features 3.5 (three tall chimneys, light coursed stone vs dark brick now distinct, ell porch present); Materials/color 3.5 (white weatherboard/grey metal roof correct); Footprint fit 3.5 (128.5 m2 L matches joined house, outbuildings excluded). Regression: openings regular, chimney silhouette correct, no irregular-window regression.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Roof intersections between the three joined units remain busy, though stepped heights and unit rhythm now read.
footprintProblem: none for house (128.5 m2 L matches); farm outbuildings outside footprint, not modelled
