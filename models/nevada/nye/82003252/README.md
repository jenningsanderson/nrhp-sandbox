---
nrhp_ref: 82003252
name: Tonapah Public Library
state: nevada
county: nye
city: Tonopah
address: 171 Central
gers_id: 29153368-76f2-43ae-8284-6c36a23f5d2b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.23251528
lat: 38.068664379999994
eave_height_m: 4.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003252
anchor:
  lon: -117.23251528
  lat: 38.068664379999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000e0f3c308e14e5dc050df32a7cb084340d9e89c9fe24e5dc0c843dfddca084340459f8f32e24e5dc0105839b4c808434033203130e14e5dc081559a39c90843404caab69be04e5dc0696ff085c9084340e0f3c308e14e5dc050df32a7cb084340
  bbox:
  - -117.232582
  - 38.068625
  - -117.232459
  - 38.068715
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003252 — Tonapah Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 single-story stone low hipped roof rectangular 38x28ft, shed roof front porch four box columns low frame walls screened/infilled, coursed dressed stone front random ashlar sides/rear, 'library' stone lintel tablet over entry (lettering not modelled), stone lintels/sills, pair tall double-hung flanking entry, half windows side walls for shelving, stone chimney south slope eave, cornerstones 1906/builder (survey+photo front looking west viewed).

## Match decision

REASSIGNED by shape: top 89m2 thin 19x4.7m implausible; chosen 68m2 8.9x7.6m at 8.3m vs documented 99m2, assumptive.
Anchor = footprint ring vertex-mean (-117.23251528, 38.068664379999994),
never the NRHP point [-117.23252336699994, 38.068784246000064]. Footprint 68.0 m2,
dist 8.3 m, score 31.7, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 6.0 m. 1 story; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): four square porch box columns, low screened/infilled porch walls with screened upper panels leaving central entry open, half-window lintels, larger stone chimney, enlarged library lintel tablet panel (no lettering); 68 m2 trace vs documented 99 m2 remains flagged too-small/assumptive, no better candidate in match record. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003252 Tonapah Public Library

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 68 m2 trace is well under documented 99 m2 (38x28 ft); shed porch columns/screening, half windows and library lintel tablet are weak.
footprintProblem: too-small

## Assessment
Low hipped stone library form and paired tall sash present.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Verify/rematch footprint or flag too-small; detail porch, half windows, stone chimney and lintel tablet (no lettering).

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: four square porch box columns, low screened/infilled porch walls with screened upper panels leaving central entry open, half-window lintels, larger stone chimney, enlarged library lintel tablet panel (no lettering); 68 m2 trace vs documented 99 m2 remains flagged too-small/assumptive, no better candidate in match record. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4b,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 68 vs 99m2.
footprintProblem: too-small

Assessment: Low hip stone, shed porch box columns screened walls, half windows, chimney, lintel tablet no lettering.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
