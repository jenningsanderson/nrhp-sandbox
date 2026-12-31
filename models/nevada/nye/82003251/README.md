---
nrhp_ref: 82003251
name: Tonapah Mining Company House
state: nevada
county: nye
city: Tonopah
address: Queen St.
gers_id: abc84f77-2ac6-4fad-b374-800a51d61ee8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.22523266666667
lat: 38.068816
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003251
anchor:
  lon: -117.22523266666667
  lat: 38.068816
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008908ff22684e5dc07ffb3a70ce084340844bc79c674e5dc0ee06d15ad1084340cf4c309c6b4e5dc0e124cd1fd3084340bcadf4da6c4e5dc02618ce35cc084340e7a8a3e36a4e5dc02d095053cb084340ff04172b6a4e5dc0780ab952cf0843408908ff22684e5dc07ffb3a70ce084340
  bbox:
  - -117.225394
  - 38.068705
  - -117.225074
  - 38.068943
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003251 — Tonapah Mining Company House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1904 frame L-plan 1-story intersecting hipped shingled roof, one brick+two stone original chimneys, splayed entrance porch at L niche large gable ventilator window above, triple 1-over-1 windows central wall below porch, other evenly located 1-over-1, boxed eaves/moulded cornices/routed porch posts (survey+photo looking south viewed).

## Match decision

Same point as Cottage; top 3.6m score36.4 383m2 merged outline assigned here, L sub-volume centred, anchor unverified.
Anchor = footprint ring vertex-mean (-117.22523266666667, 38.068816),
never the NRHP point [-117.22536202799995, 38.06893901700005]. Footprint 382.8 m2,
dist 3.6 m, score 36.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.8 m, total 6.6 m. 1 story; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): splayed (trapezoid) entrance porch deck/posts/gable at the L niche, enlarged gable ventilator window, lintels over triple windows below porch, eave band on second L wing; 383 m2 merged outline remains recorded with L sub-volume centred. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003251 Tonapah Mining Company House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 383 m2 merged outline and rectangular massing lose the L-plan, splayed entrance porch at the L niche and large gable ventilator window.
footprintProblem: merged-oversize

## Assessment
Three chimneys and intersecting hip present; identity porch missing.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Record merged/centred status, rebuild L volumes with splayed porch, triple windows and ventilator gable.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: splayed (trapezoid) entrance porch deck/posts/gable at the L niche, enlarged gable ventilator window, lintels over triple windows below porch, eave band on second L wing; 383 m2 merged outline remains recorded with L sub-volume centred. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4b,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 383m2 merged centred.
footprintProblem: too-big

Assessment: L-plan intersecting hip, splayed porch gable ventilator, triple windows, 3 chimneys.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
