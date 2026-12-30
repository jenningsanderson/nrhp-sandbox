---
nrhp_ref: 82003231
name: Golden, Frank, Block
state: nevada
county: nye
city: Tonopah
address: Brougher and Main Sts.
gers_id: 4b9b0b6a-7757-4227-9d74-35ad1730b5d1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.2313032
lat: 38.0681359
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003231.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003231.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003231
anchor:
  lon: -117.2313032
  lat: 38.0681359
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000d9942bbccb4e5dc0f3f9cd69bb084340b31c322fd14e5dc06cda7ba7b808434000474c9ad04e5dc0c7455acfb50843409eaa8c90cb4e5dc01980fc5bb808434015b07845cb4e5dc036db2626b9084340d9942bbccb4e5dc0f3f9cd69bb084340
  bbox:
  - -117.2315176
  - 38.0680484
  - -117.2311567
  - 38.0682194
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
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003231 — Golden, Frank, Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1902 two-story stone commercial 30 ft wide x 100 ft deep at Main/Brougher corner, splayed corner first-floor entry, independent window/door openings both levels, plate-glass storefront modifications on Main, originally flat parapet with two cut-stone band courses (removed 1912 when lodge raised roof/parapet), concrete lintels/sills, fireproof steel shutters, first concrete sidewalk in Tonopah (1903 photo viewed; modelled with raised parapet, bands retained as evidence of original).

## Match decision

REASSIGNED by exact size: Belvada Hotel e2795199 31.7x16.7 m/532 m2 is the neighbouring hotel block, rejected; chosen 4b9b0b6a 30.6x10.1 m vs documented 30.5x9.1 m, 24.1 m assumptive, flagged.
Anchor = footprint ring vertex-mean (-117.2313032, 38.0681359),
never the NRHP point [-117.23092644099995, 38.06803056600006]. Footprint 307.8 m2,
dist 24.1 m, score 15.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Vanwood Variety Store. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 8.3 m. Two-story stone block; parapet height inferred from 1903 photo.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): splayed corner volume with paired entry doors on the diagonal, two projecting cut-stone band courses, raised parapet with cap band, dark independent storefront/upper openings, steel shutter panels flanking upper front windows. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003231 Golden, Frank, Block

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3/2/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Splayed corner first-floor entry, cut-stone band courses and raised parapet are faint/absent; independent openings read pale and uniform.
footprintProblem: reassigned-assumptive

## Assessment
Exact-size stone block (30.6x10.1 vs 30.5x9.1 m) correctly distinguished from Belvada.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Splay corner entry, add two band courses and parapet profile, contrast storefront/upper openings and steel shutters.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4a,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Openings still small/pale, reassigned.
footprintProblem: unsure-match

Assessment: Exact-size 2-story stone block, splayed corner entry, 2 band courses raised parapet, shutters.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
