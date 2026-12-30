---
nrhp_ref: 82003239
name: Nye County Mercantile Company Building
state: nevada
county: nye
city: Tonopah
address: 147 Main St.
gers_id: 1ff73ec9-5168-429c-adac-3c96a92a813c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.23153075
lat: 38.06857371666667
eave_height_m: 7.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003239.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003239.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003239
anchor:
  lon: -117.23153075
  lat: 38.06857371666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000049ff8128ce4e5dc0c422861dc6084340c6a70018cf4e5dc069b16f82ca084340d58d1c8ed34e5dc082e50819c8084340353a3135d34e5dc035f2d47ec6084340d634947fd24e5dc0a6c123e0c60843401e43b6e2d14e5dc0e9ea330cc408434049ff8128ce4e5dc0c422861dc6084340
  bbox:
  - -117.2316623
  - 38.0684829
  - -117.2313329
  - 38.0686801
publishable: false
footprint_problem: one-of-several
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

# 82003239 — Nye County Mercantile Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1905 two-story concrete-block commercial, strictly symmetrical facade, broad metal cornice modillions/dentils/moulded frieze, 2nd-level evenly placed alternating paired/independent double-hung, three Doric cast-iron columns defining four storefront bays (stair entry, double-door storeroom entry, two 2-part storefronts), enclosed toplights (survey+photo looking west viewed).

## Match decision

Overlapping duplicate outlines 253/358/628m2 all ~13m; chosen middle 358m2 25.2x15.8m assumptive, anchor unverified.
Anchor = footprint ring vertex-mean (-117.23153075, 38.06857371666667),
never the NRHP point [-117.23127514799995, 38.06875403200007]. Footprint 357.5 m2,
dist 13.0 m, score 27.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.8 m, total 8.8 m. 2 stories; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): broad projecting cornice with frieze and 26 modillion brackets, storefront girder band, three thicker Doric columns with capitals/bases defining four bays, upper windows revised to alternating paired/independent rhythm; duplicate-outline choice (middle 358 m2) re-checked against match record and kept flagged assumptive. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003239 Nye County Mercantile Company Building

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
Largest discrepancy: Broad modillion/dentil cornice is absent and alternating paired/independent upper windows and four storefront bays with three Doric columns are only partly legible; chosen outline is one of three overlapping duplicates.
footprintProblem: duplicate-outline

## Assessment
Two-story symmetrical concrete-block massing present.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Add cornice/frieze, column-defined bays and alternating upper rhythm; verify which duplicate outline is correct.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: broad projecting cornice with frieze and 26 modillion brackets, storefront girder band, three thicker Doric columns with capitals/bases defining four bays, upper windows revised to alternating paired/independent rhythm; duplicate-outline choice (middle 358 m2) re-checked against match record and kept flagged assumptive. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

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
Largest discrepancy: Middle of 3 duplicate outlines unverified.
footprintProblem: one-of-several

Assessment: Broad cornice modillions/frieze, 3 Doric columns 4 bays, alternating paired/independent upper.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
