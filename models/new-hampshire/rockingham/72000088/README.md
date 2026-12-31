---
nrhp_ref: 72000088
name: Smith, Simeon P., House
state: new-hampshire
county: rockingham
city: Portsmouth
address: The Hill (154 High St.)
gers_id: c78b8136-24c0-4513-a2da-78d08763b48c
overture_version: 2
status: held
lon: -70.759904425
lat: 43.07831035
eave_height_m: 5.7
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000088
sculpt: sculpt.py
anchor:
  lon: -70.759904425
  lat: 43.07831035
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000236f14b4a4b051c045c82f72058a4540a66a717ca3b051c058c9c7ee028a4540f09b0cd89fb051c0f16778b3068a454037001b10a1b051c0de66e036098a4540236f14b4a4b051c045c82f72058a4540
  bbox:
  - -70.7600527
  - 43.0782145
  - -70.7597561
  - 43.0784062
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-4): assumptive Hill-cluster identity
  in 228m2 likely-merged footprint on generic shared NRHP point, east half unmodelled;
  verify identity (JUDGE, mean 3.20 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-4): assumptive Hill-cluster
    identity in 228m2 likely-merged footprint on generic shared NRHP point, east half
    unmodelled; verify identity (JUDGE, mean 3.20 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000088 — Smith, Simeon P., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Evidence: NPS Text Section 7 + Photos viewed. 1810 double-pile Federal, central stair hall, two brick chimney stacks piercing ridge parallel to street, balanced facade pair of windows Federal caps first story either side of central doorway pilasters/triangular pediment, single attic gable window each end, later exterior entrance/stair northern end, originally clapboard covered asbestos (photo dark siding), 2-over-2 sash.

## Match decision

MATCH assumptive identity_held: generic NRHP point; REJECTED fbb0de7f 430m2 north across Deer and 1e08d645 89m2 office square (too small for double-pile). Chosen c78b8136 228m2 rectangle (county pool, Beck candidates) SE/east edge of Hill toward 154 High St, Overture height 8.36m matches gable total; footprint likely merged with adjoining Hill house, Smith modelled as west/main block with adjoining east massing, flagged. Chosen GERS `c78b8136-24c0-4513-a2da-78d08763b48c` v2, score 24.8, dist 15.2 m, area 227.7 m².
Anchor = footprint ring vertex-mean (-70.759904425, 43.07831035), never the NRHP point [-70.76089004899995, 43.07896940400008].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination and photo.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, portico/steps/pilasters as documented; lettering not modelled.
5. Fix round addressing judge's largest discrepancy: blank east adjoining block removed - only the Smith house modeled, east half of merged footprint deliberately unmodeled; asymmetric front (window pair west of offset door, single east) with Federal first-story caps, end wall four windows/story + attic, later exterior stair/entrance at north end, invented portico columns removed for documented pilasters + triangular pediment over transom row. Awaiting re-judge.

Eave 5.7/total 8.4m from 2-story+attic gable photo proportion; Overture height 8.36m corroborates total. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 72000088 Smith, Simeon P., House
Judge agent: 8d8509b8-1e22-41e1-b76a-0cba05060e6f
Final scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Remove or clearly separate the blank east adjoining block so only the Smith house is modeled
footprintProblem: merged
Half the modeled mass is a blank adjoining Hill house from the merged 228 m2 footprint, overwhelming the Smith block.
Smith facade is made symmetric 5-bay; photo/text show door with a window pair on one side, Federal caps on first-story windows.
End wall gets 2 windows per story vs text four per story plus attic window; later exterior stair on the north end is missing.
Door columns/portico are invented; text has pilasters and triangular pediment over a transom row.
Dark asbestos-over-clapboard tone and brick ridge chimneys are right, but merged footprint and assumptive identity cap the score.

## Re-judge after stage 5
Re-judge scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Verify the assumptive identity in the merged footprint (east half now unmodeled) and align the exterior stair with the north-end entrance it serves
footprintProblem: merged
Removing the blank east adjoining block is the single biggest fix in this group: only the Smith house remains, with asymmetric front, Federal caps, four end windows per story plus attic, and documented pilasters/pediment/transom replacing invented portico columns.
Improvement vs prior mean 2.40; regression check: window regularity good, but the new stair flight sits at the west-north corner disconnected from the rear door, a silhouette detail without evidence at that spot.
Held on footprint fit 2 — merged/assumptive match with half the footprint deliberately unmodeled — despite the much better building.
