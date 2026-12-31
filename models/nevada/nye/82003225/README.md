---
nrhp_ref: 82003225
name: Clinton, Charles, Stone Row House
state: nevada
county: nye
city: Tonopah
address: 151 Central
gers_id: d998236d-64ce-4f88-beb5-3926dd014fd1
overture_version: 1
status: finished
held_reason: null
lon: -117.2327265
lat: 38.06863
eave_height_m: 3.5
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003225.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003225.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003225
anchor:
  lon: -117.2327265
  lat: 38.06863
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000207bbdfbe34e5dc0637e6e68ca08434072874d64e64e5dc081cb63cdc8084340aeb9a3ffe54e5dc0e107e753c70843405cad1397e34e5dc0c3baf1eec8084340207bbdfbe34e5dc0637e6e68ca084340
  bbox:
  - -117.232812
  - 38.068583
  - -117.232641
  - 38.068677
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
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003225 — Clinton, Charles, Stone Row House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1905 single-story roughly coursed stone, narrow rectangular plan on long narrow lot, modest hipped roof (asphalt over wood shingle), enclosed shallow eaves, entrance at end wall to long hallway, series of rooms along length, discrete double-hung windows with concrete lintels/sills.

## Match decision

REASSIGNED by form: top f4117e5e 596 m2 merged complex rejected, 0bdcd3e9 17x17 m square contradicts narrow plan; chosen d998236d 14.0x5.4 m narrow rectangle, 25.2 m, flagged.
Anchor = footprint ring vertex-mean (-117.2327265, 38.06863),
never the NRHP point [-117.23240014999999, 38.06850786500007]. Footprint 75.8 m2,
dist 25.2 m, score 14.8, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.5 m, total 5.2 m. One story; hip ridge inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): dark discrete double-hung sash against stone, projecting concrete lintel and sill blocks at every long-side window, end-wall entrance emphasised with stone columns, shed canopy and steps. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003225 Clinton, Charles, Stone Row House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Discrete double-hung windows with concrete lintels/sills read pale/uniform and the end-wall entrance/hallway legibility is weak.
footprintProblem: reassigned-assumptive

## Assessment
Narrow rectangular plan correctly chosen over merged/square candidates; modest hip correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Contrast sash, add concrete lintel/sill bands, emphasise end entrance.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4a,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Reassigned by form 25m.
footprintProblem: unsure-match

Assessment: Narrow stone row, modest hip, dark sash w concrete lintels/sills, end entrance canopy/columns.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
