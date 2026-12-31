---
nrhp_ref: 82003235
name: McDonald, Irving, House
state: nevada
county: nye
city: Tonopah
address: 191 Booker
gers_id: 507e9fd1-25a5-4dad-b8ac-3d9861a48c5e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.23264069999999
lat: 38.065006350000004
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003235.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003235.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003235
anchor:
  lon: -117.23264069999999
  lat: 38.065006350000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000afc277ace34e5dc0763d2c2f54084340084d5cd8e44e5dc018cb9992510843404a592b7fe34e5dc0d10a671250084340f1ce4653e24e5dc02f7df9ae52084340afc277ace34e5dc0763d2c2f54084340
  bbox:
  - -117.2327176
  - 38.0649436
  - -117.2325638
  - 38.0650691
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

# 82003235 — McDonald, Irving, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 1.5-story cut/dressed stone, rectangular ~30x38ft with rear south addition, hipped asphalt roof bellcast at eaves, cross gable N-S with shiplap dormers/tall windows, hipped porch along north+east on box columns with wood deck/low railing, tall double-hung stone-facade windows, smaller casements in porch infill, rear west extension+garage (survey+photo facing north viewed).

## Match decision

Top candidate 2.5m, score37.5, 96m2 vs documented ~106m2.
Anchor = footprint ring vertex-mean (-117.23264069999999, 38.065006350000004),
never the NRHP point [-117.23266029199999, 38.06508878100004]. Footprint 95.7 m2,
dist 2.5 m, score 37.5, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.4 m. 1.5 stories; heights inferred from photo.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): cross gable rebuilt with tall shiplap dormer fronts (siding bands, tall dark dormer windows front/rear, no odd triangles), smaller porch-infill casements distinct from tall stone-facade sash, porch wrapped along the east side on box columns with deck/rail/hipped roof, rear addition/garage volume with wide door (placement inside trace inferred). Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003235 McDonald, Irving, House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Cross-gable shiplap dormers render as odd triangles and rear addition/garage and porch infill casements are weak.
footprintProblem: assumptive

## Assessment
Hipped bellcast roof, north+east porch on box columns and stone palette correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Rebuild cross gable with tall dormer windows, differentiate porch infill casements from tall stone-facade sash.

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
Largest discrepancy: Porch/dormer still faint, top trace 2.5m.
footprintProblem: none

Assessment: Cross-gable tall shiplap dormers, N+E porch box columns, infill casements vs tall sash, rear garage.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
