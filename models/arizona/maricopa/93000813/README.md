---
nrhp_ref: '93000813'
name: Arizona Academy--North Hall and South Hall
state: arizona
county: maricopa
city: Phoenix
address: 1325 N. 14th St.
gers_id: adac07fa-1129-49f0-8e11-4d7bbf7693da
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.05140154
lat: 33.46370111
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000813.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000813.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000813
sculpt: sculpt.py
anchor:
  lon: -112.05140154
  lat: 33.46370111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000f9bce2a947035cc0ad3a06bf68bb4040627836f54b035cc0c47cd4ba68bb40406e991df34b035cc0f7d0990f63bb4040441a70f14b035cc0cfd325885fbb4040e5fa2df04b035cc0b92d36525bbb4040e53f49264c035cc0b92d36525bbb40407aff1f274c035cc0c272dfc556bb4040749e0ce94b035cc02db308c556bb4040687d25eb4b035cc0a6c7009a52bb40405c5c3eed4b035cc0fb4795174fbb4040d9942bbc4b035cc0cc8179234ebb4040a0a28f9e47035cc0c67c8a2d4ebb4040db5e1ca647035cc0eb4db10f57bb4040e135f97747035cc0800d881057bb40406ad4e87a47035cc09080762c5bbb4040b2df6ea447035cc09080762c5bbb4040f9bce2a947035cc0ad3a06bf68bb4040
  bbox:
  - -112.051523
  - 33.4633221
  - -112.0512371
  - 33.4641341
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000813 — Arizona Academy--North Hall and South Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1920 North+South Halls, nearly identical Colonial Revival stucco brick, each 50x50ft 2.5-story on sunken basement, hip asphalt roof with 4 gabled dormers, facing each other across plaza, central raised portico pedimented gable on 4 wood posts, segmental-arch paired double-hung windows all facades, Palladian dormer over portico. Photos 1+3 viewed (both halls).

## Match decision

Chosen GERS `adac07fa-1129-49f0-8e11-4d7bbf7693da` v1, score 90.0, dist 0.0 m,
area 2211.3 m². point-in merged 2211m2 campus footprint 26.6x89.8; two documented 15.2m square halls placed at north/south ends, ca.1960 Odd Fellows Hall centre omitted; identity_held merged/complex.
Anchor = footprint ring vertex-mean (-112.05140154, 33.46370111), never the NRHP point
(-112.05151361499998, 33.463691453000024). Mapillary not used — NPS text/photos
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

Palette WALL [0.88, 0.85, 0.78, 1] / ROOF [0.42, 0.4, 0.38, 1] / dark glass accent, texture
`stucco`, from documented materials in evidence above. Heights eave
7.6 m / total 11.2 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity_held merged, hall positions at footprint ends inferred; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Merged-campus allocation: both documented 15.2 m (50 ft) halls shifted west within footprint leaving the east strip for the plaza/Odd Fellows Hall end (centre building still omitted, non-historic), grass-plaza slab with symmetrically placed sidewalk strips modelled between the facing porticos, paired windows now split sub-panels instead of single arch panels. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
