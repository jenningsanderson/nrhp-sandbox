---
nrhp_ref: 82003256
name: Water Company of Tonapah Building
state: nevada
county: nye
city: Tonopah
address: Burro and Brougher Aves.
gers_id: 33acaebc-135e-4199-b569-137346a1a110
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.229781375
lat: 38.068291625
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003256.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003256.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003256
anchor:
  lon: -117.229781375
  lat: 38.068291625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000e828e56b54e5dc05d70067fbf084340a3b1f677b64e5dc03ace6dc2bd084340800f5ebbb44e5dc0dc2dc901bb0843409e42aed4b34e5dc0ab75e272bc084340a4ffe55ab44e5dc0048d9944bd084340e60819c8b34e5dc0fe9b1727be084340b66ad784b44e5dc04b051555bf084340a9bc1de1b44e5dc075cc79c6be0843400e828e56b54e5dc05d70067fbf084340
  bbox:
  - -117.229887
  - 38.068207
  - -117.229723
  - 38.068344
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003256 — Water Company of Tonapah Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Single-story wood frame rectangular ~30x50ft original double-pitched metal roof, shiplap siding shingled skirt below floor main west facade, offset doorway+three independent 2-over-2 double-hung, single-run stair to entry deck, louvered gable ventilators, painted 'Water Co. of Tonopah' gable signage (lettering not modelled), side half/full double-hung (survey+photo looking east viewed).

## Match decision

Same point as Firehouse; chosen 119m2 at 8.5m vs documented 139m2, Firehouse assigned combined 398m2.
Anchor = footprint ring vertex-mean (-117.229781375, 38.068291625),
never the NRHP point [-117.22985417499996, 38.06841508400004]. Footprint 119.3 m2,
dist 8.5 m, score 31.5, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 7.0 m. 1 story; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): louvered gable ventilator panel with slats, enlarged painted gable sign panel (no lettering), shingled skirt band, attached entry deck on posts with stair and rail to the offset door, sash lintels. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003256 Water Company of Tonapah Building

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Louvered gable ventilators, painted gable signage panel, shingled skirt and stair-to-entry-deck are absent/detached.
footprintProblem: assumptive

## Assessment
Rectangular double-pitched frame form and shiplap/clapboard palette correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Add gable vents/sign panel (no lettering), skirt, offset door with three 2/2 sash and attached stair/deck.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: louvered gable ventilator panel with slats, enlarged painted gable sign panel (no lettering), shingled skirt band, attached entry deck on posts with stair and rail to the offset door, sash lintels. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4b,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Deck/sign faint, split trace 119 vs 139m2.
footprintProblem: unsure-match

Assessment: Rectangular gable shiplap, gable vent/sign panel no lettering, skirt, deck/stair offset door.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
