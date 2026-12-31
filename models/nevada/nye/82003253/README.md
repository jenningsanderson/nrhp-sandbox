---
nrhp_ref: 82003253
name: Tonapah Volunteer Firehouse and Gymnasium
state: nevada
county: nye
city: Tonopah
address: Brougher and Burro Sts.
gers_id: 124da333-8847-412e-be1b-fdeb85092b16
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.22964016666667
lat: 38.06857316666667
eave_height_m: 7.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003253
anchor:
  lon: -117.22964016666667
  lat: 38.06857316666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f9db9e20b14e5dc015e126a3ca08434068b3ea73b54e5dc0bdfdb968c8084340d3838252b44e5dc043acfe08c30843403acb2c42b14e5dc0245f09a4c40843401004c8d0b14e5dc0e107e753c708434023a30392b04e5dc029b4acfbc7084340f9db9e20b14e5dc015e126a3ca084340
  bbox:
  - -117.229825
  - 38.068452
  - -117.229527
  - 38.068684
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003253 — Tonapah Volunteer Firehouse and Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Firehouse 1907 two-story pitched roof behind high metal false front 35x50ft horizontal corrugated iron, cornice console ends, three 2nd-floor double-hung, two double vehicle openings+central doorway, early hipped front porch three posts, side 2-over-2 both levels; adjacent gymnasium 1+2-story masses 70ft deep x30ft wide common wall similar false front cornice consoles, small central entry flanked two double-hung each side, front 1-story + taller 1.5-story gym proper independent pitched metal roofs clerestory eaves (survey+photo looking SE viewed).

## Match decision

Same point as Water Co; combined documented ~358m2 matches chosen 398m2 at 9.5m; Water Co assigned 119m2, duplicate avoided.
Anchor = footprint ring vertex-mean (-117.22964016666667, 38.06857316666667),
never the NRHP point [-117.22985417499996, 38.06841508400004]. Footprint 397.9 m2,
dist 9.5 m, score 30.5, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (metal), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.4 m, total 9.2 m. Firehouse 2 stories/gym 1.5; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): high metal false-front panels (contrasting roof-metal, above eaves) with cornice caps and enlarged console ends for both firehouse and gymnasium, all front openings re-cut on the panel face (two vehicle openings + central doorway, three upper sash, gym entry/windows), stronger hipped porch on three posts, gym clerestory windows/eave band. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003253 Tonapah Volunteer Firehouse and Gymnasium

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2/2/1/4/4 = 2.60
Verdict: HELD
Largest discrepancy: High metal false fronts with cornice consoles — the identity of both firehouse and gymnasium — are absent, exposing plain gable roofs; vehicle openings and clerestory gym mass missing.
footprintProblem: assumptive-combined

## Assessment
Combined footprint size matches documented firehouse+gym; metal palette correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Add false fronts/consoles, two vehicle openings plus central doorway, hipped porch, gym entry/windows and clerestory eaves.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: high metal false-front panels (contrasting roof-metal, above eaves) with cornice caps and enlarged console ends for both firehouse and gymnasium, all front openings re-cut on the panel face (two vehicle openings + central doorway, three upper sash, gym entry/windows), stronger hipped porch on three posts, gym clerestory windows/eave band. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4b,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Combined trace split w Water Co.
footprintProblem: unsure-match

Assessment: Firehouse+gym false fronts consoles, vehicle openings central door hipped porch, gym entry/clerestory.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
