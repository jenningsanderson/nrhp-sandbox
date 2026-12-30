---
nrhp_ref: 82003244
name: Shields, E. R., House
state: nevada
county: nye
city: Tonopah
address: 351 St. Patrick
gers_id: c9c31d10-403a-4f21-ad24-fe14cacdd631
overture_version: 1
status: finished
held_reason: null
lon: -117.22886575
lat: 38.0657075
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003244
anchor:
  lon: -117.22886575
  lat: 38.0657075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a54a94bda54e5dc0e94482a96608434017f2086ea44e5dc0b267cf656a084340bd8c62b9a54e5dc02e55698b6b08434033a31f0da74e5dc066321ccf67084340a54a94bda54e5dc0e94482a966084340
  bbox:
  - -117.228946
  - 38.065633
  - -117.228786
  - 38.065782
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003244 — Shields, E. R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1904 wood-frame 1-story ~30x40ft shiplap cantoned corners/plain frieze, truncated-pyramid roof flat deck+wood balustrade Neo-Colonial, front hipped projection pair 1-over-1 double-hung offsetting symmetry, recessed entry porch west pitched roof two turned columns spindlework-simulating beam/jig-cut brackets/rail, paired double-hung major windows cornice moulding/screen sash scrollwork, early rear frame addition (survey+photo front looking south viewed).

## Match decision

REASSIGNED by size: top overlapping 185m2; chosen 116m2 at 5.4m vs documented ~111m2.
Anchor = footprint ring vertex-mean (-117.22886575, 38.0657075),
never the NRHP point [-117.22873143099997, 38.06572447800005]. Footprint 115.6 m2,
dist 5.4 m, score 34.6, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.9 m, total 6.4 m. 1 story; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): solid truncated deck block seating the wood balustrade on all four sides (no longer floating), recessed porch with thicker turned columns, spindle beam, brackets and rail, paired-window projection cornice/lintels, cantoned corner strips. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003244 Shields, E. R., House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/4/2/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Flat-deck wood balustrade floats above the truncated-pyramid roof; recessed entry porch with turned columns/spindlework and front hipped projection are weak.
footprintProblem: reassigned-assumptive

## Assessment
Size-matched trace, shiplap/clapboard palette and regular paired sash correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Seat balustrade on deck, build porch columns/beam/brackets/rail and paired-window projection.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: solid truncated deck block seating the wood balustrade on all four sides (no longer floating), recessed porch with thicker turned columns, spindle beam, brackets and rail, paired-window projection cornice/lintels, cantoned corner strips. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4b,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Size-matched trace.
footprintProblem: none

Assessment: Truncated pyramid deck balustrade seated, recessed porch turned columns spindle beam, paired projection/windows cantoned corners.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
