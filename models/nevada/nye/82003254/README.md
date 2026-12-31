---
nrhp_ref: 82003254
name: Tonapah-Extension Mining Company Power Building
state: nevada
county: nye
city: Tonopah
address: Main St.
gers_id: 5c85973e-9776-405a-a422-835cc6681e8f
overture_version: 2
status: finished
held_reason: null
lon: -117.218826
lat: 38.060605949999996
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003254
anchor:
  lon: -117.218826
  lat: 38.060605949999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dde40176ff4d5dc02c5cfba7c0074340f939f4cc014e5dc07dbe77e5c4074340fedc8607034e5dc03dd52137c3074340e28794b0004e5dc0ec72a5f9be074340dde40176ff4d5dc02c5cfba7c0074340
  bbox:
  - -117.2189349
  - 38.0605156
  - -117.2187171
  - 38.0606963
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003254 — Tonapah-Extension Mining Company Power Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

c.1920 rectangular fired brick ~30x60ft double-pitched asphalt roof, stepped parapet gables three recessed bays each, large freight entrances central bays, four-bay side walls multiple-pane metal casements, large doorway east corner north wall, corbelled/denticulated bay tops basketweave central gable bays, contrasting brick lintel/sill bands (survey+photo looking SE viewed).

## Match decision

Shared generic Main St point with Liquor/Verdi; chosen 166m2 19.1x8.7m at 30.3m is exact documented size 167m2 18.3x9.1m, point error flagged (cf. Bass exact-size reassign).
Anchor = footprint ring vertex-mean (-117.218826, 38.060605949999996),
never the NRHP point [-117.21927961899996, 38.06063150400007]. Footprint 165.8 m2,
dist 30.3 m, score 9.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.0 m. 1 tall story; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): thicker/taller stepped parapet gables with trim caps at both ends, pilaster-defined three recessed bays per gable with denticulated bay-top rows, basketweave central panels, freight-door slats/surrounds, projecting contrasting lintel/sill bands. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003254 Tonapah-Extension Mining Company Power Building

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
Largest discrepancy: Stepped parapet gables with three recessed bays, corbelled/denticulated bay tops and basketweave central bays are absent; freight entrances weak.
footprintProblem: reassigned-exact-size

## Assessment
Exact documented size trace and four-bay metal casement sides correct; brick palette correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Add stepped parapets/recessed bays and freight doors, contrasting brick lintel/sill bands.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: thicker/taller stepped parapet gables with trim caps at both ends, pilaster-defined three recessed bays per gable with denticulated bay-top rows, basketweave central panels, freight-door slats/surrounds, projecting contrasting lintel/sill bands. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4b,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Exact size but shared point 30m.
footprintProblem: unsure-match

Assessment: Brick double-pitched, stepped parapet gables 3 recessed bays denticulation basketweave freight doors, lintel/sill bands, 4-bay casements.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
