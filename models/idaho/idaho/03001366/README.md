---
nrhp_ref: '03001366'
name: Baker, James V. and Sophia, House
state: idaho
county: idaho
city: Cottonwood
address: 204 Broadway St.
gers_id: 7f48ad97-2256-46be-a847-333b4bf692b9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.3511891125
lat: 46.047392275
eave_height_m: 6.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001366.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001366.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001366
sculpt: sculpt.py
anchor:
  lon: -116.3511891125
  lat: 46.047392275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000016bab7c777165dc039e16fc50f064740395fecbd78165dc0d415c7dc10064740f28414f277165dc0f1283a371206474062bebc007b165dc00deebdae150647408b20297d7c165dc061b0d128130647409245f5317a165dc0c27cc38e100647406836d9507b165dc0f9af62a70e06474003d3c49679165dc0e2e995b20c06474016bab7c777165dc039e16fc50f064740
  bbox:
  - -116.3513482
  - 46.0472625
  - -116.3510608
  - 46.0475367
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001366 — Baker, James V. and Sophia, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1912 Craftsman/Shingle/Swiss Chalet house, L-shaped, main 49x28.5ft, stone/concrete foundation, weatherboard+shingle walls, wood-shake front gable with two very large dormer projections below ridgeline, recessed full-length north porch (battered posts on paneled pedestals, curved spandrels, frieze+modillions), offset Craftsman door, cottage window flanked by 12/1 sash, shingled second story half-timbering, enclosed centre balcony shed roof flanked by 9-lite squares, east squared bay cottage+12/1 sash, south paired 15/1 gable, west large projecting gable paired 12/1, corbelled brick chimney, recent SW garage/shop 36x28ft partial hip demoted. Photos SW/porch/door/brackets.

## Match decision

score 90 point-in-footprint, 321.7m2 outline includes garage addition; main house inset to documented size, garage demoted low at SW.
Candidate 7f48ad97-2256-46be-a847-333b4bf692b9 v4 score 90.0, dist 0.0m, area 321.7m2, height 6.285436630249023, evidence ['point-in-footprint', 'dist 0.0m']; score>=34.
Anchor = footprint ring vertex-mean (-116.3511891125, 46.047392275), never the NRHP point [-116.35122867099994, 46.04745050100007].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -39deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 6.4 m / total 10.4 m from nomination stories/dimensions and photo proportion.
Wall [0.84, 0.78, 0.66, 1], roof [0.42, 0.34, 0.27, 1], accent dark glass, texture clapboard — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Garage addition demoted not detailed; half-timbering/diamond balusters simplified. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

First-story weatherboard differentiated from shingled half-timbered second story and dormer projections, with frieze/modillion band and knee braces; porch battered posts on paneled pedestals with curved spandrels; plain cottage and 12-over-1 sash without grid blocks; south windows and paired gable sash restored; recent garage attached at its outline position and demoted in height/material, recorded footprintProblem too-big.

footprintProblem: too-big
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Judge reviews

# 03001366 — Baker, James V. and Sophia, House — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 3.0/3.0/2.5/2.5/2.5 = 2.7
Verdict: HELD
Largest discrepancy: Shingle/half-timbered second story and porch posts/pedestals are absent, and the garage reads as a detached box.
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Front gable with dormer projections, recessed north porch band, enclosed centre balcony, east bay and west projecting gable are indicated, but all walls are one cream colour so weatherboard vs shingle/half-timbering, frieze/modillions and knee braces vanish. Cottage/12-over-1 windows are grids, south elevation is blank with faint rectangles, chimney is cream, L-plan is unclear, and the recent garage in the outline is demoted to a separated low box with grid doors (FP capped).

## Fix instructions (next round)

- Differentiate first-story weatherboard from shingled half-timbered second story/dormers; add frieze/modillion band.
- Porch battered posts on paneled pedestals with curved spandrels; plain cottage/12-over-1 sash without grids.
- Restore south windows/paired gable sash; attach or clearly demote garage and record footprintProblem too-big.

Final scores: 3/3/3/2.5/2.5 = 2.8
Verdict: HELD
Largest discrepancy: Recent garage still reads detached with grid doors and both wall stories are too dark against photos; garage-inclusive outline caps footprint fit.
footprintProblem: too-big
