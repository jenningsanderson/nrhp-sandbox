---
nrhp_ref: '83002381'
name: Newman, A. G., House
state: idaho
county: lincoln
city: Shoshone
address: 309 E. C St.
gers_id: a3474f14-ffab-4a83-a967-7d7f93142709
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.405648
lat: 42.9316425
eave_height_m: 3.3
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002381
sculpt: sculpt.py
anchor:
  lon: -114.405648
  lat: 42.9316425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009acfb9dbf5995cc03a419b1c3e774540897e6dfdf4995cc0eb3bbf28417745407008556af6995cc014cfd902427745408159a148f7995cc063d4b5f63e7745409acfb9dbf5995cc03a419b1c3e774540
  bbox:
  - -114.405718
  - 42.931583
  - -114.405578
  - 42.931702
footprint_problem: unsure-match
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002381 — Newman, A. G., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged HELD), `stage-5.gltf`
(judge fix round, = candidate). No stage-4 (judge gate scores stage 3).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story house, shingled pyramid roof centred red-brick chimney, narrow enclosed eaves/entablature, originally square approx 24x24 ft with low ~12 ft wide hipped rear addition (glassed porch half), facade centred door flanked by pair of double-hung windows left and square casement right, concrete lintels, side windows curved heads brick relieving arches, white trim. Photo from southwest viewed; small roof finial/chimney flashing not modelled as a cross/spire.

## Match decision

Top candidate 163 m2 irregular merged outline rejected; chosen a3474f14 11.1x7.6 m/85 m2 at 25.3 m converges with 7.3 m square + rear addition (total ~10.9x7.3 m). Assumptive reassignment, unsure-match. Chosen GERS `a3474f14-ffab-4a83-a967-7d7f93142709` v2, score 14.7, dist 25.3 m, area 85.3 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.405648000, 42.931642500), never the NRHP point (-114.40531102099999, 42.93179238300007).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at 67.2 degrees, 11.1x7.6 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Eave 3.3 m/total 5.9 m pyramid from photo.
Wall [0.24, 0.21, 0.19, 1], roof [0.34, 0.3, 0.26, 1], accent [0.08, 0.11, 0.14, 1], texture stone;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Which of the south-side candidates is 309 E C St unverified. Mapillary not used.

## Stage 5 fix (after HELD stage-3 judge, mean 2.90, footprintProblem: unsure-match)

Rear addition low ~12 ft wide hipped, glassed porch half over half-height stone; pyramid + tall centred red-brick chimney; muted entablature. Identity unverified; cap: unsure-match.

Ship everything, quality noted; verdict remains HELD until re-judge.

## Judge reviews

# Judge — 83002381 Newman, A. G., House (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: Facade pair of double-hung windows left, centred door, square casement right, side curved-head windows and dark lava walls match photo; plain sash. But pyramid roof reads hip with ridge, centred red-brick chimney is a dark stub with cream cap, entablature/eaves weak, rear addition too large/tall and blank (glassed porch half absent). Reassigned footprint at 25.3 m is unsure-match, capped.

Fix instructions: 1. Verify 309 E. C St identity among south-side candidates before pass. 2. Shrink rear addition to low ~12 ft wide hipped form, glassed porch on half. 3. True pyramid roof, taller red-brick centred chimney. 4. White trim/entablature and concrete lintels, muted.

Scores: 3/3.5/2.5/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Rear hipped addition is a full-width tall block overwhelming the originally square 24x24 ft house; identity unproven.
footprintProblem: unsure-match

Final scores: 3.5/3.5/3/2.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Identity remains unsure-match and the saturated brown pyramid roof contradicts light shingles in the photo.
footprintProblem: unsure-match
