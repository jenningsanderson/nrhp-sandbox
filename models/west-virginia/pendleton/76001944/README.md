---
nrhp_ref: '76001944'
name: Old Judy Church
state: west-virginia
county: pendleton
city: Petersburg
address: 10 mi. S of Petersburg on U.S. 220
gers_id: d8bd5b8f-1626-4272-aaa5-0d55bb8ea18f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -79.2183682
lat: 38.86675425
eave_height_m: 4.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001944.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001944.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001944
anchor:
  lon: -79.2183682
  lat: 38.86675425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000092fd3dc2facd53c09c3d867df16e434092d56311f9cd53c026b1ff95f06e4340b0c0fcbaf8cd53c0a82dbf1df26e4340b0e8d66bfacd53c01eba4505f36e434092fd3dc2facd53c09c3d867df16e4340
  bbox:
  - -79.2184301
  - 38.8667171
  - -79.2183063
  - 38.8667914
publishable: false
footprint_problem: partial
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001944 — Old Judy Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Log church 1836-38/1848, 24x28 ft, hewn white-pine logs 18in, eleven logs high (walls over 16 ft), one opening per side: 3x6 ft east door, c.3x4 ft window on each other elevation, 14 ft pine ceiling, gallery over entrance. Photo: dark horizontal log walls, steep gable, single multi-pane window centred in gable end, one side window.


## Match decision

Dist 5.9 m score 34.1, 51.6 m2 footprint 9.5x5.5 m vs nomination 8.5x7.3 m: area close but ML outline too narrow/long (flagged shape mismatch); only candidate within 226 m, accepted provisionally, nomination proportions noted.
Anchor = footprint ring vertex-mean (-79.2183682, 38.86675425),
never the NRHP point [-79.21839702599993, 38.86668107000003]. Footprint 51.6 m2,
dist 5.9 m, score 34.1, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (board-and-batten), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.0 m from nomination
description + photo proportion; Overture height 8.606249809265137 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix (held, pending re-judge)
Implemented JUDGE.md fixes, largest first: plan re-rooted to documented
24x28 ft (8.53 x 7.32 m) centred on the footprint anchor instead of the
long/narrow 9.4x5.4 m ML outline (footprint shape mismatch remains
flagged; fit may stay <3 honestly); roof overhang trimmed 0.40->0.22 m;
log banding continued across both gable triangles; windows resized to
documented c.3x4 ft with pale lintel trim distinguishing openings.
Opening count (one per elevation) unchanged. `rounds/stage-5.gltf` ==
`candidate.gltf`; `render.png` regenerated. Held pending re-judge; not
re-judged by fixer.

## Judge reviews

# JUDGE — 76001944 Old Judy Church

Independent judge (did not sculpt). Evidence: Section 7 (24x28 ft log church, walls >16 ft, one opening per side: east 3x6 ft door, c.3x4 ft window each other side, hand-split shingle gable) and photo (dark horizontal logs, steep gable, centred gable-end window); render and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Steep gable and tall single volume correct, but model plan 9.4x5.4 m is long/narrow against documented near-square 8.5x7.3 m; roof overhang reads as a sharp oversailing plane. |
| Openings/bays | 4.0 | Exactly one opening per elevation, door plus three centred windows, matching Section 7; window proportions a little tall/square vs 3x4 ft. |
| Features | 3.5 | Log-course bands and entry steps present; plain unbanded gable triangle and no door/window trim distinction. |
| Materials/color | 3.5 | Dark brown logs and grey-brown roof match photo; board-and-batten texture is a proxy, gable too uniformly brown. |
| Footprint fit | 2.5 | 51.6 m2 area close but ML outline 9.5x5.5 m vs 8.5x7.3 m documented; only candidate within 226 m, score 34.1 at 5.9 m, shape mismatch honestly flagged. |

Final scores: 3.0/4.0/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Plan proportions: the footprint forces a long narrow church where the nomination documents a near-square 24x28 ft building.

Specific fix instructions:
- Reconcile plan to documented 24x28 ft proportions (widen/shorten within/against footprint, or rematch) and re-aim gable/door axis accordingly.
- Band/log the gable triangles and trim the roof overhang to photo proportion.
- Regression/detail: opening count/rhythm correct, no unevidenced complexity; silhouette steep gable correct, no dormer/chimney invented.

footprintProblem: partial

## Re-judge — stage 5 (independent, did not sculpt/fix)
Plan now reads near-square at documented 24x28 ft with banded gables, trimmed overhang and one correctly sized opening per elevation; no regression in opening count or steep-gable silhouette. The improvement is real but deliberately departs from the long/narrow ML trace, so footprint fit stays honestly below 3 and gates the verdict despite the mean.
Final scores: 4.0/4.0/3.5/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Correct documented plan no longer matches the shape-mismatched footprint trace it is anchored to.
footprintProblem: partial
