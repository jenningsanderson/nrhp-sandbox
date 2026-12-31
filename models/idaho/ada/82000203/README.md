---
nrhp_ref: '82000203'
name: Gakey, J. H., House
state: idaho
county: ada
city: Boise
address: 1402 Franklin St.
gers_id: bd6f1dd3-6262-4091-ba0b-e9e89f6ab4cd
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.206157925
lat: 43.62410525
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000203.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000203.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000203
sculpt: sculpt.py
anchor:
  lon: -116.206157925
  lat: 43.62410525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ed5bf7a0310d5dc0631a97bbe0cf45401d59f965300d5dc0ebddc435e3cf4540c30a5cc3310d5dc055eaa39de4cf4540e0efbcf9320d5dc074232c2ae2cf4540ed5bf7a0310d5dc0631a97bbe0cf4540
  bbox:
  - -116.2062363
  - 43.6240458
  - -116.206079
  - 43.6241643
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000203 — Gakey, J. H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story brick veneer...heavy hipped roof on exposed rafters...front-to-back ridgebeam; attic dormers front and right also hip-and-ridge...buff brick...stone lintels/sills...bowed dining bay right, polygonal hall bay left"; blocky porch posts. Photo from southwest.

## Match decision

Chosen bd6f1dd3 v1 dist2.0 area84m2, 8.4x10.3m; 5ac287d3 (16.8m NW) is the neighbouring house, rejected. Footprint excludes porch/bays, hence too-small; model kept inside outline.
Anchor = footprint ring vertex-mean (-116.206157925, 43.62410525), never the NRHP point
(-116.20609089699997, 43.62407923400008).
footprintProblem: too-small

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.4 m / total 9.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.76, 0.64, 0.44, 1], roof [0.34, 0.32, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Bays compressed inside footprint; rafter tails omitted.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/4/2/4/2 = 3.0
Verdict: HELD
Largest discrepancy: footprint excludes porch and bays, so the bowed and polygonal bays are compressed away and the chimney pokes outside the outline
footprintProblem: too-small

Two-story buff-brick massing, hipped roof, hip dormers and tall sash are credible. But the documented bowed dining bay and polygonal hall bay do not read, porch posts are thin rather than blocky, rafter tails are absent, and the too-small footprint caps the verdict.

Fix round (stage-5, one round, scores/verdict unchanged): side walls inset so bowed/polygonal bays protrude within outline with sash on front and bevels; chimney pulled inside outline; blocky square porch posts; rafter tails under front eave. Too-small footprint cap remains as judged. Plinth cap clipped.

## Re-judge (stage-5)

Scores: 3/4/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: footprint excludes porch and bays, so bowed/polygonal bays remain compressed within the outline
footprintProblem: too-small

Candidate byte-identical to stage-5. Buff-brick two-story massing, hipped roof and dormers, bay sash on front and bevels, blocky porch posts, rafter tails and chimney inside outline verified; too-small footprint caps the verdict at HELD.
