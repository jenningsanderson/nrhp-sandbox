---
nrhp_ref: 82003228
name: Curtis, Uri B., House/Tasker L. Oddie House
state: nevada
county: nye
city: Tonopah
address: Ellis St.
gers_id: 39d04529-1f14-4d9b-8258-02fe44c5dbe5
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.231005375
lat: 38.063397875
eave_height_m: 3.6
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003228.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003228.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003228
anchor:
  lon: -117.231005375
  lat: 38.063397875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000056b9c4dc74e5dc056af6c301e0843402e88ed93c84e5dc06d1915dd1f084340b64eb747ca4e5dc03f73d6a71c0843405891d101c94e5dc0934957fa1a084340056b9c4dc74e5dc056af6c301e084340
  bbox:
  - -117.2310962
  - 38.0633233
  - -117.2309145
  - 38.0634724
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003228 — Curtis, Uri B., House/Tasker L. Oddie House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Single-story wood frame, series of stacked gable-roofed units, asymmetrical intersecting double-pitched roof, three gabled walls at main facade each with bayed window under hipped roof, fourth bay at north intersecting gable, original 2/2 double-hung sash, recessed shed-roof entry separating south two bays (1902) from third bay (ca.1905), contemporary siding/asphalt shingles (c.1906 front photo viewed).

## Match decision

REASSIGNED to avoid duplicate GERS: NRHP point identical to Boak House 82003217 whose size-exact footprint is 18ec4e8c; chosen next footprint 39d04529 14.6 m/126 m2 assumptive, flagged unverified.
Anchor = footprint ring vertex-mean (-117.231005375, 38.063397875),
never the NRHP point [-117.23080058, 38.06351772000005]. Footprint 125.9 m2,
dist 14.6 m, score 25.4, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 6.1 m. Stacked gables; ridge/chimney heights from c.1906 photo, inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): form polish only: dark 2/2 sash in the three bayed fronts, eave bands on the three gabled units, recessed entry given a deck, door and steps; footprint identity explicitly NOT verified - cache check 2026-12-30 confirms both Ellis St. records share the identical NRHP point and candidate list (Boak size-exact 18ec4e8c at 10.5 m, this trace 39d04529 at 14.6 m/126 m2), with no address/aerial evidence in cache to confirm this trace is the Oddie house, so anchor stays unverified and footprint fit remains the held reason. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003228 Curtis, Uri B., House/Tasker L. Oddie House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Footprint was assigned to avoid duplicate GERS at the identical NRHP point as Boak House, so identity/anchor are unverified despite good form.
footprintProblem: duplicate-point-unverified

## Assessment
Stacked gables, three bayed windows with hipped caps and recessed entry match c.1906 photo well.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Verify this trace is the Oddie house (address/aerial) before publishing anchor; keep three gabled bayed fronts.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4a,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity unverified duplicate NRHP point w Boak.
footprintProblem: unsure-match

Assessment: Stacked gables, 3 bayed fronts hipped caps dark 2/2 sash, recessed entry deck/steps.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
