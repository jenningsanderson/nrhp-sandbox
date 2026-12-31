---
nrhp_ref: '94001525'
name: Anderson--Johannes House
state: arizona
county: maricopa
city: Phoenix
address: 127 N. 10th Ave.
gers_id: 38898f86-7968-4107-8fd5-08b20abcf659
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.08559679
lat: 33.45027993
eave_height_m: 4.0
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001525.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001525.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001525
sculpt: sculpt.py
anchor:
  lon: -112.08559679
  lat: 33.45027993
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000063c790ad78055cc0969526a5a0b94040d40ca9a278055cc0ab07cc43a6b94040082ea0617b055cc02280e552a6b94040bb4b3d667b055cc0d0a1670ea4b94040d2e693707c055cc04d1f7013a4b94040e42373767c055cc0dd13da28a1b940403f19880a7a055cc025da441ca1b94040d3d85e0b7a055cc0d251b3aca0b9404063c790ad78055cc0969526a5a0b94040
  bbox:
  - -112.0857216
  - 33.450215
  - -112.085488
  - 33.4503883
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 94001525 — Anderson--Johannes House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Anderson-Johannes House, 1-story wood frame clapboard 20x35ft, steep side-gable wood-shingle roof, faces west onto 10th Ave, shed wraparound veranda truncated posts (north portion enclosed), 1/1 double-hung windows, central entry, shingled gable walls + ventilators, boxed eaves, wood porch deck; second historic house at rear in footprint omitted. Photo 1 viewed.

## Match decision

Chosen GERS `38898f86-7968-4107-8fd5-08b20abcf659` v1, score 31.2, dist 8.8 m,
area 341.8 m². nearest 8.8m NW, footprint incl rear house; main+west veranda shrunk toward NRHP point; identity_held merged.
Anchor = footprint ring vertex-mean (-112.08559679, 33.45027993), never the NRHP point
(-112.08545647799997, 33.450140705000024). Mapillary not used — NPS text/photos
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

Palette WALL [0.85, 0.82, 0.74, 1] / ROOF [0.5, 0.42, 0.34, 1] / dark glass accent, texture
`clapboard`, from documented materials in evidence above. Heights eave
4.0 m / total 7.4 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity_held merged footprint; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Merged reallocation: main house resized to documented 6.1x10.7 m (20x35 ft), veranda narrowed to 2.3 m and wrapped around the north side with enclosed north portion modelled, second historic rear house added as a plain range in the east footprint block, gable ventilators both ends. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
