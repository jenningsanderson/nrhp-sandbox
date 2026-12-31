---
nrhp_ref: 82003238
name: Nye County Courthouse
state: nevada
county: nye
city: Tonopah
address: McCulloch St.
gers_id: 14d7d5d6-9cfa-4e6a-abad-2f542dc420aa
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.22653659999999
lat: 38.06573635
eave_height_m: 8.0
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003238.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003238.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003238
anchor:
  lon: -117.22653659999999
  lat: 38.06573635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000179b560a814e5dc0bff6274c730843404a6e5ee6854e5dc0a0a0b9f36908434078222d3a7e4e5dc06a50340f60084340082ea0617b4e5dc055151a8865084340128596757f4e5dc0763579ca6a0843404fa61b727d4e5dc015072ba96e084340179b560a814e5dc0bff6274c73084340
  bbox:
  - -117.2269226
  - 38.0654315
  - -117.2262806
  - 38.0660186
publishable: false
footprint_problem: too-big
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

# 82003238 — Nye County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1905 courthouse 2-story coursed ashlar symmetrical 50x60ft, pyramidal roof+central dome, moulded/denticulated cornice, round-arch 1st + segmental-arch 2nd symmetrical windows, NW main compound-arch portal; 1907 rear addition extending 25ft SW ashlar hipped roof similar detail; three 1-story concrete-block flat-roof additions side/rear grouped vertical windows (survey+photo looking east viewed).

## Match decision

Nearest 6.8m 1693m2 merged courthouse-campus footprint (53x41m) far larger than documented buildings; model is documented sub-volumes centred in footprint, anchor unverified.
Anchor = footprint ring vertex-mean (-117.22653659999999, 38.06573635),
never the NRHP point [-117.22696318799996, 38.065679999000054]. Footprint 1693.2 m2,
dist 6.8 m, score 33.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.0 m, total 14.5 m. 2 stories+dome; heights inferred, dome total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): compound-arch portal (larger arch, flanking columns, entablature, wider steps), keystones over round/segmental arches, dentil brackets, grouped vertical window pilasters and parapet caps on the concrete-block additions, drum windows; merged 1693 m2 campus footprint remains recorded/flagged with documented sub-volumes centred (no rematch in cache record). Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003238 Nye County Courthouse

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 1693 m2 merged campus footprint dwarfs the documented courthouse; concrete-block additions render as pale blank slabs and the compound-arch NW portal is absent.
footprintProblem: merged-campus

## Assessment
Pyramidal roof with central dome and ashlar palette correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Record merged footprint, keep documented sub-volumes centred, add portal, round/segmental arch rhythm and grouped vertical windows on additions.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: compound-arch portal (larger arch, flanking columns, entablature, wider steps), keystones over round/segmental arches, dentil brackets, grouped vertical window pilasters and parapet caps on the concrete-block additions, drum windows; merged 1693 m2 campus footprint remains recorded/flagged with documented sub-volumes centred (no rematch in cache record). Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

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
Largest discrepancy: 1693m2 merged campus, additions slab-like.
footprintProblem: too-big

Assessment: Pyramidal dome, compound-arch portal, round/segmental arches keystones dentils, grouped addition windows.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
