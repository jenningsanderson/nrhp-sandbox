---
nrhp_ref: 82003237
name: Nevada-California Power Company Substation and Auxiliary Power Building
state: nevada
county: nye
city: Tonopah
address: Corner of Knapp and Cutting Sts.
gers_id: a471b294-a583-4fe5-a890-fd1d22818da7
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.23610125
lat: 38.069249225
eave_height_m: 5.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003237.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003237.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003237
anchor:
  lon: -117.23610125
  lat: 38.069249225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004cf9b59a1a4f5dc0fbc33b65da084340f2aa18f81b4f5dc0c27ef4f2e00843406eac1ff61d4f5dc0c94164ecdf084340c8fabc981c4f5dc06dc7d45dd90843404cf9b59a1a4f5dc0fbc33b65da084340
  bbox:
  - -117.2362037
  - 38.0691335
  - -117.2359988
  - 38.0693649
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003237 — Nevada-California Power Company Substation and Auxiliary Power Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1905/1912 large rectangular 1.5-story stone substation, moderately sloped double-pitched metal roof terminated at main facade by stepped parapet gable, 1-story shed element along south wall with pedimented gable, uncoursed cut stone, stone water table/plinth, three doorways+one window different sizes main facade, five evenly spaced double-hung south windows, north wall power-line connections (survey+photos looking west/oblique viewed).

## Match decision

Nearest 6.8m assumptive 262m2; overlapping duplicate 249m2 at 9.1m rejected.
Anchor = footprint ring vertex-mean (-117.23610125, 38.069249225),
never the NRHP point [-117.23627457299995, 38.06930686700008]. Footprint 262.2 m2,
dist 6.8 m, score 33.2, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 8.2 m. 1.5 stories; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): thicker/taller stepped parapet gable with trim caps terminating the double-pitched roof, south shed front rebuilt with pedimented gable roof and five evenly spaced windows on its face, stone plinth/water-table bands, lintels over the three main-facade doorways. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003237 Nevada-California Power Company Substation and Auxiliary Power Building

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Stepped parapet gable terminating the double-pitched roof and the 1-story south shed element with pedimented gable are absent; main facade doorways/window sparse.
footprintProblem: assumptive

## Assessment
Large rectangular stone substation massing and nearest-trace match plausible.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Add stepped parapet, south shed volume, stone water table/plinth and three doorways plus five south windows.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: thicker/taller stepped parapet gable with trim caps terminating the double-pitched roof, south shed front rebuilt with pedimented gable roof and five evenly spaced windows on its face, stone plinth/water-table bands, lintels over the three main-facade doorways. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4b,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Shed/parapet small in render, duplicate trace rejected.
footprintProblem: unsure-match

Assessment: Stepped parapet gable, south shed pediment+5 windows, plinth/water table, 3 doorways.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
