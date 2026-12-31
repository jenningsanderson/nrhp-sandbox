---
nrhp_ref: 82003241
name: Sawle, Judge W. A., House
state: nevada
county: nye
city: Tonopah
address: 155 Central St.
gers_id: f4117e5e-3bf4-4374-b8fd-ab82d5c42ae8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.23252064
lat: 38.06836151
eave_height_m: 3.7
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003241.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003241.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003241
anchor:
  lon: -117.23252064
  lat: 38.06836151
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000007a562d44e24e5dc02fa2ed98ba084340882afc19de4e5dc0e1b6b6f0bc0843402e07d561e04e5dc0a0ea460ec70843408c31b08ee34e5dc0ee8dc646c5084340b0dc1cf8e24e5dc0962023a0c20843404b5f63f2e14e5dc02b984231c3084340fe68931ee14e5dc033f1587dbf0843400fa3d6eae14e5dc0e068c70dbf08434010eb8d5ae14e5dc005a73e90bc084340f72f5a91e24e5dc0293ba2e7bb0843407a562d44e24e5dc02fa2ed98ba084340
  bbox:
  - -117.232639
  - 38.0681945
  - -117.232306
  - 38.0685747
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

# 82003241 — Sawle, Judge W. A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1904 single-story frame/shiplap T-plan perpendicular to street creating front recess, intersecting hipped roof, veranda around three front wall planes hipped roof on six routed posts jig-cut brackets/turned balustrade, two front entrances each with single 2-over-2 double-hung, other discrete 2-over-2 windows plain casings/cornice moulding (survey+photo front facing SW viewed).

## Match decision

Top 1.3m score38.7 but 596m2 merged outline 36x24m; T-house sub-volume centred, anchor unverified.
Anchor = footprint ring vertex-mean (-117.23252064, 38.06836151),
never the NRHP point [-117.23242479299995, 38.06856314100003]. Footprint 595.8 m2,
dist 1.3 m, score 38.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.7 m, total 6.2 m. 1 story; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): veranda extended around the three front planes (side decks/roofs along both stem walls joining the front porches, routed posts, jig brackets and balustrade rails on all planes); 596 m2 merged trace remains recorded with T-plan sub-volume centred. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003241 Sawle, Judge W. A., House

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
Largest discrepancy: 596 m2 merged outline is far larger than the T-plan house; veranda around three front planes on six routed posts with brackets/balustrade is only partial.
footprintProblem: merged-oversize

## Assessment
Intersecting hip and front recess present; clapboard/shiplap palette correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Record merged trace/centred sub-volume, complete three-plane veranda posts/brackets/rail and two front entrances.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: veranda extended around the three front planes (side decks/roofs along both stem walls joining the front porches, routed posts, jig brackets and balustrade rails on all planes); 596 m2 merged trace remains recorded with T-plan sub-volume centred. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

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
Largest discrepancy: 596m2 merged outline centred sub-volume.
footprintProblem: too-big

Assessment: T-plan recess, veranda 3 planes posts brackets balustrade, 2 entrances.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
