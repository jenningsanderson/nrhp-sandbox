---
nrhp_ref: '94001520'
name: DeMund, Lester D., House
state: arizona
county: maricopa
city: Phoenix
address: 363 E. Monte Vista
gers_id: f095ff89-7658-4db6-8082-0ae2b0866a71
overture_version: 2
status: held
held_reason: identity_held nearest with small margin
lon: -112.06651621
lat: 33.47149936
eave_height_m: 4.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001520.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001520.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001520
sculpt: sculpt.py
anchor:
  lon: -112.06651621
  lat: 33.47149936
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004ad1cabd40045cc0af43352559bc404020240b9840045cc065c746205ebc4040fbe5931543045cc047ae9b525ebc4040c68a1a4c43045cc0bb25396057bc40409163eb1942045cc04ab20e4757bc4040d829560d42045cc020b75f3e59bc40404ad1cabd40045cc0af43352559bc4040
  bbox:
  - -112.0666075
  - 33.4714135
  - -112.0664425
  - 33.4716285
publishable: false
footprint_problem: none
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
  held_reason: identity_held nearest with small margin
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001520 — DeMund, Lester D., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1930 Tudor Revival painted brick 1.5-story modified T plan, intersecting steep gable + overlapping gable shake roof, semi-elliptical arched entry with false half-timbering, large tiered facade chimney with stone copings/pots, cast-stone quoins, steel casements 8-pane, oriel east, rear flat dormers + solarium, faces north. Photo 1 viewed.

## Match decision

Chosen GERS `f095ff89-7658-4db6-8082-0ae2b0866a71` v2, score 27.6, dist 12.4 m,
area 282.9 m². nearest 12.4m NE candidate chosen over 15.2m NW neighbour, both north of point on south side of Monte Vista; identity_held (margin small).
Anchor = footprint ring vertex-mean (-112.06651621, 33.47149936), never the NRHP point
(-112.06667226299999, 33.47131839300005). Mapillary not used — NPS text/photos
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

Palette WALL [0.88, 0.86, 0.8, 1] / ROOF [0.38, 0.32, 0.26, 1] / dark glass accent, texture
`stucco`, from documented materials in evidence above. Heights eave
4.4 m / total 9.2 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity_held nearest with small margin; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): False half-timbering grid (dark verticals/horizontals) added in the arched-entry gable, rear gabled dormers replaced by flat-roofed dormers, painted-brick texture tinted pale via wall factor. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

6. Stage 6 (fix round 2, feature depth vs stage-5 largest discrepancy — steel casements/quoins panel-and-band only; identity/footprint unchanged): 8-pane steel-casement muntin grids (1 vertical + 3 horizontal) on all modelled rectangular windows incl. solarium, alternating cast-stone quoin blocks at entry-pavilion north corners and facade-chimney front corners, chimney tier copings, exposed rafter tails at north/east eaves, and stepped oriel corbels. Wall colour: `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL [0.88, 0.86, 0.8, 1], saved as `rounds/stage-6.gltf` (candidate identical, 3392 tris vs 1664 stage-5, bbox height unchanged). Regression check vs stage 5: window positions/sizes unchanged and regular, muntins subdivide existing panels only.

## Judge reviews

Awaiting independent judge.
