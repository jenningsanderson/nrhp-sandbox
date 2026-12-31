---
nrhp_ref: 77001304
name: Warner, Orlando W., House
state: utah
county: grand
city: Moab
address: Mill Creek Rd.
gers_id: f91aa6b4-89ac-4cef-9f31-b02e9546d2dd
overture_version: 1
status: held
lon: -109.53252984000001
lat: 38.5623698
eave_height_m: 6.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001304
anchor:
  lon: -109.53252984000001
  lat: 38.5623698
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006da00ac913625bc0a8644a35fd474340062b4eb516625bc0de1be846fd4743406b6688be16625bc0987b9285f9474340d2db44d213625bc063c4f473f94743406da00ac913625bc0a8644a35fd474340
  bbox:
  - -109.5326382
  - 38.5623002
  - -109.5324576
  - 38.5624169
publishable: false
footprint_problem: unsure-match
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
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 77001304 — Warner, Orlando W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Orlando W. Warner House (c.1890), Mill Creek Rd (1010 S Mill Creek Dr), Moab. Section 7 + Photos pp.1-6 viewed. Two-story I-form adobe brick painted white, 3-bay front (east) with two-story 4-column porch across entire facade, medium gables partial cornice return, corbelled end chimneys, large rear section broken gable roof, recessed 2-story side porches (west enclosed c.1910, south balcony rail in photo), sunroom/carport late-1950s. Fruit warehouse c.1910 150yd north is second contributing building, NOT modelled.

## Match decision

REASSIGNED/identity-held: nearest candidate 45.2m, score 0, 197m2 15.5x12.9m rectangle NE of NRHP point; convergence: published coordinates 38.562383,-109.532599 fall ~5m from this footprint centroid (dx39,dy29 rel. NRHP point), size fits I-form+rear section; next candidate 87c15df6 154m2 NW rejected (no coordinate convergence). Anchor unverified.
Anchor = footprint ring vertex-mean (-109.53252984000001, 38.5623698), never the NRHP
point [-109.53299229599997, 38.56209809600006]. Footprint 196.8 m2, dist 45.2 m,
score 0.0, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.4 m. Eave 6.6/ridge 9.4m from photo proportion two stories + medium gable; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (HELD judge round, largest discrepancy first): Front wall inset so two-story 4-column porch sits inside trace (anchor still reassigned/unverified, published-coordinate convergence in match notes); broken-gable rear roof (two slopes), recessed south balcony + west enclosed side porch, slim corbelled end chimneys, cornice returns, sparse side/rear windows replacing regular grids, single porch columns. Regression/detail: I-form massing, 3-bay front, white stucco retained. Saved `rounds/stage-5.gltf` = candidate; rendered and viewed. Pending independent re-judge (stage-6 gate); quality scores in JUDGE.md are the stage-3 scores, not updated.

## Judge reviews

# Judge review — 77001304 Warner, Orlando W., House (Utah, grand)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 4/5
- Footprint-fit: 2/5

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity is reassigned to a 197 m2 trace 45 m from the NRHP point and the two-story porch is then built 2.2 m outside that footprint, so neither anchor nor plan is verified; rear/side complexity is simplified into two plain gabled boxes.
footprintProblem: unsure-match

## Critique

- I-form two-story massing, medium gables and full-width two-story 4-column porch with rail/steps capture the front elevation; porch roof is a flat shed slab rather than integrated porch roofs, and columns are doubled/thick.
- Front 3-bay fenestration is right; side/rear windows are invented regular grids, recessed side porches (west enclosed, south balcony), sunroom/carport and broken-gable rear roof are absent.
- White painted adobe/stucco colour is the best material match in the tranche, but three oversized black chimney blocks replace corbelled end chimneys; partial cornice returns missing.

## Fix instructions (next round)

- Verify the reassigned footprint against address/coordinate evidence and keep the porch within the verified plan or record the overhang as unverified; do not present the anchor as settled.
- Model broken-gable rear section and recessed side porches, slim corbelled chimneys to the gable ends, add cornice returns, and evidence-check side/rear bays.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model), UT-4 HELD tranche. Rendered `candidate.gltf` (verified identical to `rounds/stage-5.gltf`) and `rounds/stage-3.gltf` from two azimuths with a z-buffer renderer, and compared against the cache-ut4 nomination Section 7 text/photos, the building README, and the prior JUDGE.md above. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Categories: massing/roof, openings/bays, features, materials/color, footprint-fit.

Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Footprint identity is still a reassigned, unverified trace 45 m from the NRHP point (anchor unverified), so plan/anchor cannot pass however well the porch now sits inside the trace.
footprintProblem: unsure-match

- Two-story I-form massing, full-width two-story 4-column porch with rail/steps, 3-bay front and white stucco match the front photo; broken-gable rear roof, recessed south balcony and west enclosed porch are now attempted.
- Rear roof planes intersect crudely, three black chimney blocks are not slim corbelled end chimneys, west side porch reads as a pergola, shutters are absent, and a pale slab extends beyond the walls.

Regression check: Stage-3 to stage-5: improvement (porch inside trace, single columns, sparse side/rear windows, side porches added); rear-roof complexity added without clean geometry is a mild over-complication, front rhythm retained.
