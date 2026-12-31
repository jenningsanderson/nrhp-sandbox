---
nrhp_ref: 82003236
name: McKim, H. A., Building
state: nevada
county: nye
city: Tonopah
address: Main and Oddie Sts.
gers_id: d04031b0-d190-4016-a0da-6100bdf22f13
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.2318349
lat: 38.069361549999996
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003236
anchor:
  lon: -117.2318349
  lat: 38.069361549999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000002cf62ced84e5dc0fe3a81fae0084340a3f7d73cd84e5dc0f3c64961de08434022fab5f5d34e5dc0939e33b3e008434081d14087d44e5dc09e126b4ce308434002cf62ced84e5dc0fe3a81fae0084340
  bbox:
  - -117.2319828
  - 38.0692865
  - -117.231687
  - 38.0694366
publishable: false
footprint_problem: too-big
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

# 82003236 — McKim, H. A., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 two-story stone commercial, 30ft Main St facade x 66ft Oddie Ave, coursed ashlar street facades, quarry-stone rear/party walls, 2-story frame rear extension pressed-metal finish, Neoclassical Revival, central rectangular pediment at parapet, steel girder+three slender cast-iron columns over glazed storefront (orig. 3-bay+central entry), two 2nd-level paired double-hung openings flat-arch voussoirs/keystones, metal cornice both facades, symmetric Oddie 2nd-level windows (survey+photo looking SW viewed).

## Match decision

REASSIGNED by documented size: nearest named Pace 158m2 22.4x7.1m is a different building; chosen 225m2 24.2x9.3m at 18.0m vs documented 20.1x9.1m/184m2 incl. rear extension.
Anchor = footprint ring vertex-mean (-117.2318349, 38.069361549999996),
never the NRHP point [-117.23152097799999, 38.069475272000034]. Footprint 225.4 m2,
dist 18.0 m, score 22.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 8.6 m. 2 stories commercial; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): steel girder beam on three thicker cast-iron columns with capitals over the 3-bay glazed storefront, enlarged central pediment, paired upper sash flanking the original openings with voussoir bands/keystones, projecting metal cornice with brackets. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003236 McKim, H. A., Building

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Steel girder with three slender cast-iron columns over the glazed storefront is absent; central pediment is a small slab and paired upper openings/keystones faint.
footprintProblem: reassigned-assumptive

## Assessment
Two-story stone commercial massing and reassignment away from 'Pace' documented.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Add girder/columns and 3-bay storefront, enlarge pediment, pair upper sash with voussoirs/keystones and metal cornice.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: steel girder beam on three thicker cast-iron columns with capitals over the 3-bay glazed storefront, enlarged central pediment, paired upper sash flanking the original openings with voussoir bands/keystones, projecting metal cornice with brackets. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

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
Largest discrepancy: 24.2m vs documented 20.1m, reassigned.
footprintProblem: too-big

Assessment: Girder+3 cast-iron columns 3-bay storefront, pediment, paired sash voussoirs/keystones cornice.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
