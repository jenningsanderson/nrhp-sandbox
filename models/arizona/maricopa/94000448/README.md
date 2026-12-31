---
nrhp_ref: '94000448'
name: Kitchell, Denison, House
state: arizona
county: maricopa
city: Phoenix
address: 2912 E. Sherran Ln.
gers_id: e5f03aae-9385-4c63-92ac-43ef92ddc3c1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0185437
lat: 33.49019754
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000448
sculpt: sculpt.py
anchor:
  lon: -112.0185437
  lat: 33.49019754
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e79ebf1a31015cc0b0ca85cabfbe40407c783b6730015cc0b0ca85cabfbe4040a6f7e86830015cc095f7ccedb9be4040416326512f015cc06b781fecb9be4040416326512f015cc09a3e3be0babe40403617c9682e015cc09a3e3be0babe4040a157f2672e015cc0f8aa9509bfbe4040a026440a2f015cc0f8aa9509bfbe40400c676d092f015cc0df1ad82ac1be404023ebba0130015cc0df1ad82ac1be40408e2be40030015cc043363575c3be404052dfe81931015cc06cb5e276c3be4040e79ebf1a31015cc0b0ca85cabfbe4040
  bbox:
  - -112.0186221
  - 33.4900489
  - -112.0184574
  - 33.4903401
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000448 — Kitchell, Denison, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1941-42 Monterey style, 2-story irregular linear plan, brick first floor, stucco/wood-siding second, red terra-cotta Spanish tile gable+hip roofs, west entry recessed under second-story balcony porch with shed roof extension, one-story north wing + red-brick hipped addition, front-facing south ell gable, steel casements, brick chimney mass north/central. Photo 1 viewed.

## Match decision

Chosen GERS `e5f03aae-9385-4c63-92ac-43ef92ddc3c1` v1, score 30.6, dist 9.4 m,
area 300.9 m². nearest 9.4m score30.6, irregular footprint legs match irregular plan; identity_held assumptive (<34, nearest<=25m).
Anchor = footprint ring vertex-mean (-112.0185437, 33.49019754), never the NRHP point
(-112.01835667699999, 33.49012393900006). Mapillary not used — NPS text/photos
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

Palette WALL [0.62, 0.45, 0.36, 1] / ROOF [0.62, 0.36, 0.26, 1] / dark glass accent, texture
`brick`, from documented materials in evidence above. Heights eave
6.6 m / total 9.2 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity_held assumptive, two-tone walls approximated by band; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Monterey two-tone modelled: pale stucco/siding second-story bands over brick first floor (brick via wall factor), north wing lowered to one story (3.5 m eave, upper openings removed). Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
