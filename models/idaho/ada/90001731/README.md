---
nrhp_ref: '90001731'
name: Villeneuve, Charles and Martha, House
state: idaho
county: ada
city: Eagle
address: 7575 Moon Valley Rd.
gers_id: 38818590-317a-449d-86a5-d351ad9bc264
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.44832550000001
lat: 43.688463
eave_height_m: 4.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001731.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001731.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001731
sculpt: sculpt.py
anchor:
  lon: -116.44832550000001
  lat: 43.688463
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fe7e315bb21c5dc095d4096822d84540fe7e315bb21c5dc0f7ac6bb41cd8454041bcae5fb01c5dc0f7ac6bb41cd8454041bcae5fb01c5dc095d4096822d84540fe7e315bb21c5dc095d4096822d84540
  bbox:
  - -116.448386
  - 43.688376
  - -116.448265
  - 43.68855
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001731 — Villeneuve, Charles and Martha, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

one-and-one-half-story cobblestone Queen Anne, cross-gable massing, wood shingle roof overlain asphalt, cobblestone foundation/walls/fireplace 12-14in thick, side gable one room deep, front porch and rear addition consistent profile, front bay break in square shape, return eaves cedar shingle gables, east gable symmetrical windows, first-story square bay with pent roof on front-facing gable, three-quarter-width front porch turned posts/brackets/spindle, segmental cobblestone arches, one-over-one sash 3x6ft, west-end brick chimney with flared cap, 1960s rear addition replacing lean-to. Photo front porch/bay view; Photos PDF captions not digitized in text layer.

## Match decision

Only candidate 38818590 dist27.2 area187m2 19.2x9.7m long house+rear addition; no competing footprint within 400m, but distance from NRHP point leaves identity unproven, hence unsure-match. Extant photographed 2019, Eagle register 2019.
Anchor = footprint ring vertex-mean (-116.44832550000001, 43.688463), never the NRHP point
(-116.44856468699999, 43.68875850000006).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 90 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.8 m / total 8.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.58, 0.52, 0.46, 1], roof [0.44, 0.4, 0.36, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Orientation front at u+ end assumed from road; rear addition simplified; gable shingles two-tone via trim band.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 90001731 Villeneuve, Charles and Martha, House (stage-3)
Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Cross-gable massing is flattened, three-quarter porch is a token parapet, front square bay/pent roof absent, and rear addition is a blank oversized block.
footprintProblem: unsure-match
Evidence: NPS/photo: 1.5-story cobblestone Queen Anne cross-gable, cobblestone walls/fireplace, return eaves cedar shingle gables, square bay pent roof, three-quarter porch turned posts/spindle, segmental arches, 3x6 ft sash, west brick chimney, rear addition. Render: long house+addition and stone texture present; chimney token in roof, openings sparse. Only candidate but 27.2 m from NRHP point, cap unsure-match. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: cobblestone walls read as regular ashlar blocks and the rear addition is a long blank block
footprintProblem: unsure-match
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware (mean [0.69,0.63,0.55]) at az45/225 against the NPS photo. Cross-gable massing, square bay with pent roof, three-quarter porch and segmental arch are present; distance from the NRHP point leaves identity unproven, capping footprint fit at 2.
