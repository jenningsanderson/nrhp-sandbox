---
nrhp_ref: 82003248
name: Stone Jail Building and Row House
state: nevada
county: nye
city: Tonopah
address: Water St.
gers_id: fc1c3b9c-305f-42b6-a425-e2c62b3d1af0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.23055875
lat: 38.070366
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003248.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003248.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003248
anchor:
  lon: -117.23055875
  lat: 38.070366
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000025adf886c24e5dc0cec5dff604094340baf605f4c24e5dc0adbf2500ff0843400fb9196ec04e5dc048fab48afe08434092b1dafcbf4e5dc069006f810409434025adf886c24e5dc0cec5dff604094340
  bbox:
  - -117.230649
  - 38.070268
  - -117.230468
  - 38.070464
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003248 — Stone Jail Building and Row House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Two adjacent stone buildings Water St: jail 1-story rectangular 20x25ft double-pitched corrugated metal roof uncut random stone chink/mortar, enlarged north steel doorway (garage) board-and-batten gable infill two wood doors, central west window original steel bars; adjacent cut white granite row house rectangular sloping asphalt roof rear/west wall abutting jail east wall, three bays each single room separate east doorways+double-hung window, multi-light/panelled original doors (survey+photo jail oblique north viewed).

## Match decision

Top 3.1m score36.9, 277m2 combined jail+row house.
Anchor = footprint ring vertex-mean (-117.23055875, 38.070366),
never the NRHP point [-117.23068388499996, 38.07028640100003]. Footprint 277.3 m2,
dist 3.1 m, score 36.9, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 5.4 m. 1 story each; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): stage-1/2 rebuilt: jail and row house as full-depth adjacent volumes with continuous gable/shed roofs (no white gap), all openings attached to their walls - jail steel doorway, board-and-batten gable battens, barred west window; row house three door+window bays on the front. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003248 Stone Jail Building and Row House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2/2/2/4/4 = 2.80
Verdict: HELD
Largest discrepancy: Jail and row-house roofs are broken with a white gap and detached door/window elements float beside the model; row house three east bays are absent.
footprintProblem: assumptive-combined

## Assessment
Combined trace matches adjacent buildings; stone palette correct, geometry defects dominate.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Repair roof geometry/gap, attach all openings, model jail steel doorway/board gable/barred window and row-house three door+window bays.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: stage-1/2 rebuilt: jail and row house as full-depth adjacent volumes with continuous gable/shed roofs (no white gap), all openings attached to their walls - jail steel doorway, board-and-batten gable battens, barred west window; row house three door+window bays on the front. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4b,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Proportions merged/faint.
footprintProblem: none

Assessment: Jail+row adjacent full volumes continuous roofs, steel doorway board gable barred window, row 3 door+window bays.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
