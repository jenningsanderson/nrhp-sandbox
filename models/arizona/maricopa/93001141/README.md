---
nrhp_ref: '93001141'
name: Spangler--Wilbur House
state: arizona
county: maricopa
city: Mesa
address: 128 N. MacDonald St.
gers_id: 7683f93b-5252-46a7-85d5-538ccc8bf33f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.8344496
lat: 33.4180686
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001141
sculpt: sculpt.py
anchor:
  lon: -111.8344496
  lat: 33.4180686
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000608f899466f55bc07521567f84b5404065fed13769f55bc004ae2b6684b5404095826e2f69f55bc0c426327381b540409013268c66f55bc0641ef98381b54040608f899466f55bc07521567f84b54040
  bbox:
  - -111.834547
  - 33.418013
  - -111.834384
  - 33.418106
publishable: false
footprint_problem: too-small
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

# 93001141 — Spangler--Wilbur House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1915 Colonial/Italian Renaissance Revival tan wire-struck brick, 45x45ft 2-story, low pyramidal red clay-tile roof, brackets, low hipped east dormer, 3 tall chimneys (2 south 1 west), full-width east hipped tile veranda on brick piers with centred balcony + double door, paired multi-pane windows, large front plate window. Photo 1 viewed.

## Match decision

Chosen GERS `7683f93b-5252-46a7-85d5-538ccc8bf33f` v2, score 18.1, dist 21.9 m,
area 149.7 m². nearest candidate 21.9m NW, 15.1x10.3m vs documented 13.7m square, only footprint within 378m in match set, west of NRHP point consistent with east-facing house on MacDonald; identity_held assumptive.
Anchor = footprint ring vertex-mean (-111.8344496, 33.4180686), never the NRHP point
(-111.834240809, 33.41785728100007). Mapillary not used — NPS text/photos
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

Palette WALL [0.68, 0.55, 0.42, 1] / ROOF [0.6, 0.34, 0.24, 1] / dark glass accent, texture
`brick`, from documented materials in evidence above. Heights eave
6.8 m / total 9.8 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity_held assumptive nearest<=25m, depth shrunk to footprint; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Main block enlarged from 10.1x9.2 m to 12.2x9.8 m toward documented 13.7 m (45 ft) square within the 15.2x10.2 m footprint (veranda narrowed accordingly), tan wire-struck brick via wall factor. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
