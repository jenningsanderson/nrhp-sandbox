---
nrhp_ref: '94000574'
name: Ackel, Salim, House
state: arizona
county: maricopa
city: Phoenix
address: 94 E. Monte Vista Rd.
gers_id: c828a4e7-a9f3-4ab7-b904-c1ae2d0684bc
overture_version: 1
status: finished
held_reason: null
lon: -112.0698689
lat: 33.470235
eave_height_m: 7.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000574.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000574.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000574
sculpt: sculpt.py
anchor:
  lon: -112.0698689
  lat: 33.470235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000057163bd079045cc08386fe092ebc4040178f41dd76045cc08386fe092ebc4040178f41dd76045cc0e0be0e9c33bc4040154152fa78045cc0e0be0e9c33bc4040154152fa78045cc00ababda431bc404057163bd079045cc00ababda431bc404057163bd079045cc08386fe092ebc4040
  bbox:
  - -112.0699349
  - 33.470155
  - -112.0697549
  - 33.470325
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000574 — Ackel, Salim, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1920 Neo-Colonial/Italian Renaissance/Prairie glazed-brick, square 42x45ft 2.5-story, broad hipped red-tile roof with gablets on 3 facades, deep soffits paired brackets, one-story porches with square brick piers + red-tile pent roofs + cast balustrades, paired/grouped 9/1 upper and 1/1 lower windows with plaster surrounds/keystones, continuous sill band, rear 2-story projection, contributing garage omitted. Photo 1 viewed.

## Match decision

Chosen GERS `c828a4e7-a9f3-4ab7-b904-c1ae2d0684bc` v1, score 36.0, dist 4.0 m,
area 282.7 m². score36.0 dist4.0; main square + rear projection inside L footprint; garage (2nd contributing) not in matched footprint, omitted/flagged.
Anchor = footprint ring vertex-mean (-112.0698689, 33.470235), never the NRHP point
(-112.06977843199996, 33.470119132000036). Mapillary not used — NPS text/photos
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

Palette WALL [0.74, 0.62, 0.5, 1] / ROOF [0.62, 0.36, 0.26, 1] / dark glass accent, texture
`brick`, from documented materials in evidence above. Heights eave
7.4 m / total 11.0 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; side porches omitted (footprint edge), garage omitted; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Omitted side porch added in the west footprint strip (one-story, piers, hipped pent roof) with enclosed sleeping porch above it; contributing six-car garage remains outside the matched footprint and omitted (flagged), glazed brick via wall factor. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

6. Stage 6 (fix round 2, feature depth vs stage-5 largest discrepancy — weak brackets/balustrades/keystones, bulky west porch; contributing six-car garage remains outside matched footprint, omitted/flagged, no footprint/anchor change): east and west roof gablets (documented on three facades), raised keystones over south/east/west windows, paired eave brackets on south/east soffits, cast balustrades on south (gap at steps) and west porches, sleeping-porch corner piers and sill band to break its bulk. Wall colour: `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL [0.74, 0.62, 0.5, 1], saved as `rounds/stage-6.gltf` (candidate identical, 3842 tris vs 2634 stage-5, bbox height unchanged). Regression check vs stage 5: openings unchanged/regular, additions are documented features only.

## Judge reviews

Awaiting independent judge.
