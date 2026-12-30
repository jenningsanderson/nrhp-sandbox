---
nrhp_ref: 82003250
name: Tonapah Mining Company Cottage
state: nevada
county: nye
city: Tonopah
address: Queen St.
gers_id: a97a8124-189e-4310-91c9-8c6cf415163e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.225095
lat: 38.06909183333333
eave_height_m: 3.7
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003250.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003250.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003250
anchor:
  lon: -117.225095
  lat: 38.06909183333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e2395b40684e5dc0a48ae255d6084340e9103812684e5dc09e996038d7084340fbaf73d3664e5dc0f7e461a1d60843406c3d4338664e5dc0eace13cfd9084340d0b4c4ca684e5dc007b47405db08434059501894694e5dc0eb36a8fdd6084340e2395b40684e5dc0a48ae255d6084340
  bbox:
  - -117.225194
  - 38.069041
  - -117.224989
  - 38.069184
publishable: false
footprint_problem: unsure-match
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

# 82003250 — Tonapah Mining Company Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1902 one-story frame square plan shingled hipped roof, independent hipped front (west) porch full facade four turned posts, central entry flanked bay window + double-hung, moulded cornice/boxed eaves/plain frieze/shiplap two-tone scheme, second central south bay window shingled hipped roof, early pitched rear addition part screened (survey+photo looking SE viewed).

## Match decision

Same NRHP point as 82003251; top merged 383m2 assigned to House, Cottage assigned next square-ish 185m2 at 20.0m to avoid duplicate GERS, assumptive.
Anchor = footprint ring vertex-mean (-117.225095, 38.06909183333333),
never the NRHP point [-117.22536202799995, 38.06893901700005]. Footprint 185.0 m2,
dist 20.0 m, score 20.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.7 m, total 6.0 m. 1 story; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): second bay window with shingled hipped roof on the side wall, four thicker turned porch posts with capitals, two-tone shiplap skirt/frieze bands; cottage trace assignment (185 m2, avoiding duplicate GERS with 82003251) re-checked against match record and kept flagged assumptive. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003250 Tonapah Mining Company Cottage

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Trace assigned to avoid duplicate GERS at the shared point with the Mining Company House; second south bay window and four turned porch posts are weak.
footprintProblem: duplicate-point-assumptive

## Assessment
Square hipped cottage, front porch and central entry/bay present.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Verify cottage vs house trace assignment; add south bay, turned posts and two-tone shiplap distinction.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: second bay window with shingled hipped roof on the side wall, four thicker turned porch posts with capitals, two-tone shiplap skirt/frieze bands; cottage trace assignment (185 m2, avoiding duplicate GERS with 82003251) re-checked against match record and kept flagged assumptive. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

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
Largest discrepancy: Trace assigned to avoid duplicate w House.
footprintProblem: unsure-match

Assessment: Square hip, front porch turned posts, south bay hipped, two-tone shiplap bands.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
