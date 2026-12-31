---
nrhp_ref: 82003257
name: Wieland Brewery Building
state: nevada
county: nye
city: Tonopah
address: Mineral St.
gers_id: 2d12b2be-9496-45fe-bc66-fdf6c018e5ab
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.23032785000001
lat: 38.068496350000004
eave_height_m: 6.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003257.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003257.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003257
anchor:
  lon: -117.23032785000001
  lat: 38.068496350000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c327428fbd4e5dc041fcb26ac60843409fef0280be4e5dc0b3b794f3c50843401066c9d2bd4e5dc0f6285c8fc2084340349e08e2bc4e5dc0846d7a06c3084340c327428fbd4e5dc041fcb26ac6084340
  bbox:
  - -117.2303772
  - 38.0684375
  - -117.2302785
  - 38.0685552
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

# 82003257 — Wieland Brewery Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1901/1902 two-story stone into Mt Oddie hillside east Mineral St, rectangular ~20x60ft double-pitched corrugated metal roof, main east facade central lower doorway two opposing windows above, random undressed stone stepped parapet part fallen, stone lintels/sills double-hung, lengthened post-1917, 1-story frame north addition c.1930 (survey+photo oblique viewed).

## Match decision

Top named Mizpah Hotel footprint rejected as different building; chosen next 64m2 12x5.3m at 14.5m vs documented 111m2 18.3x6.1m, assumptive/partial footprint flagged.
Anchor = footprint ring vertex-mean (-117.23032785000001, 38.068496350000004),
never the NRHP point [-117.23037811599994, 38.06831128700003]. Footprint 63.5 m2,
dist 14.5 m, score 25.5, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.2 m, total 8.4 m. 2 stories hillside; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): stepped parapets with trim caps at both gable ends, stepped hillside stone base/terrace, rebuilt 1-story frame north addition with shed roof and windows, stone lintels over central lower doorway and opposing upper windows; 64 m2 partial trace vs documented 111 m2 remains flagged, no better candidate in match record. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003257 Wieland Brewery Building

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: 64 m2 partial trace vs documented 111 m2 truncates the 20x60 ft hillside brewery; stepped parapet and 1-story frame north addition absent.
footprintProblem: partial-too-small

## Assessment
Two-story stone gabled form present; extent is the defect.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Flag partial footprint/rematch; add stepped parapet, hillside base and north addition, central lower doorway with opposing upper windows.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: stepped parapets with trim caps at both gable ends, stepped hillside stone base/terrace, rebuilt 1-story frame north addition with shed roof and windows, stone lintels over central lower doorway and opposing upper windows; 64 m2 partial trace vs documented 111 m2 remains flagged, no better candidate in match record. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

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
Largest discrepancy: 64 vs 111m2 partial.
footprintProblem: too-small

Assessment: 2-story stone stepped parapets hillside base north frame addition, central door opposing upper windows lintels.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
