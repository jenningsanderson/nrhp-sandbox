---
nrhp_ref: '93000814'
name: Franklin School
state: arizona
county: maricopa
city: Phoenix
address: 1625 W. McDowell Rd.
gers_id: c9d897e5-b26c-434b-8bc9-b9ea9d579389
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.09499479
lat: 33.4651915
eave_height_m: 5.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000814.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000814.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000814
sculpt: sculpt.py
anchor:
  lon: -112.09499479
  lat: 33.4651915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b00000057c96c3510065cc087365bd482bb40402d4abf3310065cc04e36d4de96bb404069be94cb10065cc04e36d4de96bb404069be94cb10065cc06b4f7fac96bb40405664744012065cc06b4f7fac96bb40405664744012065cc048a7ae7c96bb4040d8c92ab613065cc048a7ae7c96bb4040d8c92ab613065cc0b976fddd96bb4040663387a416065cc04e36d4de96bb4040663387a416065cc0ad10fba996bb4040d672672618065cc0ad10fba996bb4040d672672618065cc0e2f5aadf96bb40408d5e0d501a065cc0e2f5aadf96bb4040221ee4501a065cc09b7faac07fbb40407578639c1a065cc09b7faac07fbb404040d8ce9c1a065cc02c0483b57bbb40405a434e0416065cc09744acb47bbb404090e3e20316065cc0be3be8c880bb4040112ff42d18065cc0be3be8c880bb404047cf882d18065cc04ba5e9fd90bb40407ac7293a12065cc04ba5e9fd90bb40400e87003b12065cc0a75b76887fbb404057c96c3510065cc0a75b76887fbb404057c96c3510065cc0d6f37f5880bb4040daef3fe80f065cc0e2b5a6d480bb4040daef3fe80f065cc046eba86a82bb404057c96c3510065cc087365bd482bb4040
  bbox:
  - -112.0953743
  - 33.4647127
  - -112.0947209
  - 33.4655418
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000814 — Franklin School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1926-27 Second Renaissance Revival wire-cut brick, 1-story 120x60ft, intersecting gable asphalt roof, faces north, symmetrical 5-part facade, central gable portico bay with 3 tall arches to recessed entry, flanking sets of five 6/6 double-hung windows, porthole ventilators, cast-stone tablets, blank inscription frieze panel, late-1940s end wings extending south forming U. Photo 1 viewed.

## Match decision

Chosen GERS `c9d897e5-b26c-434b-8bc9-b9ea9d579389` v1, score 90.0, dist 0.0 m,
area 2903.3 m². point-in merged 2903m2 campus; main+U wings shrunk inside footprint, far-south addition omitted; identity_held merged.
Anchor = footprint ring vertex-mean (-112.09499479, 33.4651915), never the NRHP point
(-112.09500867899999, 33.465389223000045). Mapillary not used — NPS text/photos
sufficient for form; identity uncertainty, where flagged, is recorded above.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on Phoenix-grid axes (u=east, v=north),
   roof forms per nomination; merged/oversize footprints shrunk to documented
   dimensions toward the NRHP point, bbox inside footprint.
2. Openings: flat dark strip-panels (sub-panels ≤1.1 m) proud of modelled wall
   planes with pale trim backing, dense regular rhythm on primary and secondary
   elevations; infilled openings as pale panels; no door/window overlap.
3. Refinement: bands/cornices, documented porches/porticos as open colonnades,
   towers/dormers/chimneys/signage only where documented (blank pale sign
   panels, no lettering).

Palette WALL [0.55, 0.33, 0.25, 1] / ROOF [0.4, 0.38, 0.36, 1] / dark glass accent, texture
`brick`, from documented materials in evidence above. Heights eave
5.2 m / total 9.0 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity_held merged, wing lengths inferred; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Merged-campus reallocation: historic main shrunk to documented 36.6x18.3 m (120x60 ft) centred on portico, late-1940s U wings shortened to v=-14 and lowered (far-south merged addition omitted), five-window sets flanking the portico, cast-stone tablets and porthole ventilators added, wire-cut brick via wall factor. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
