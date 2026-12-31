---
nrhp_ref: '93000742'
name: Immaculate Heart of Mary
state: arizona
county: maricopa
city: Phoenix
address: 909 E. Washington St.
gers_id: 6466c7fe-f4f1-4e0f-bb78-c0aa20ca39f0
overture_version: 3
status: finished
held_reason: null
lon: -112.06185351
lat: 33.44804564
eave_height_m: 9.6
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000742.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000742.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000742
sculpt: sculpt.py
anchor:
  lon: -112.06185351
  lat: 33.44804564
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000b7b41a12f7035cc0725e526b50b940400dab7823f3035cc0ad1adf7250b940404867052bf3035cc0488cf9145bb9404036fc1301f3035cc0dd4bd0155bb94040cbbbea01f3035cc04253c0875cb940401efcc401f4035cc018d412865cb94040893cee00f4035cc0adad8ed25bb9404089c38833f5035cc0ef6e0ad05bb94040ffab3363f6035cc0303086cd5bb94040946b0a64f6035cc0c5d5b7825cb94040bdd0121af7035cc09b560a815cb94040c91f0c3cf7035cc09b560a815cb940403460353bf7035cc05a9bc6f65ab94040f370a719f7035cc05a9bc6f65ab94040b7b41a12f7035cc0725e526b50b94040
  bbox:
  - -112.061965
  - 33.4477667
  - -112.0617068
  - 33.4481363
publishable: true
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
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000742 — Immaculate Heart of Mary

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1928 Second Renaissance/North Italian, stucco-sheathed brick, 150x50ft, gable roof, twin stepped 5-story domed bell towers with crosses framing recessed 3-story gable, arcaded balcony, large rose window, arched vestibule, tall arched sanctuary windows infilled stucco between pilasters, 6 bays. Photos 1-3 viewed.

## Match decision

Chosen GERS `6466c7fe-f4f1-4e0f-bb78-c0aa20ca39f0` v3, score 108.8, dist 0.0 m,
area 885.0 m². point-in-footprint + name-sim 0.75; nave shrunk to documented 15.6m width between towers within 24.0x40.9m footprint.
Anchor = footprint ring vertex-mean (-112.06185351, 33.44804564), never the NRHP point
(-112.06176027199996, 33.448000937000074). Mapillary not used — NPS text/photos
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

Palette WALL [0.87, 0.82, 0.72, 1] / ROOF [0.38, 0.36, 0.34, 1] / dark glass accent, texture
`stucco`, from documented materials in evidence above. Heights eave
9.6 m / total 19.0 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting independent judge; identity confident, footprint wider than documented sanctuary (towers/side masses); unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Stepped square tower tiers between tower tops and domes (domes/crosses raised), sanctuary pilaster strips between the 6 bays on both flanks, nave extended to footprint south edge (40.3 m overall; documented 45.7 m exceeds 40.8 m footprint depth, so depth capped by footprint). Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

6. Stage 6 (fix round 2, feature depth vs stage-5 largest discrepancy — weak stepped tower tiers; 150x50 ft sanctuary still capped by footprint, no footprint/anchor change): stepped-tier cornices between tower arched openings, tower corner buttress/pilaster strips, corbelled rose-window hood, gable-rake corbelling, arcaded-balcony deck with balustrade, and entry pilasters with capitals, all documented in Section 7. Wall colour: `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL [0.87, 0.82, 0.72, 1], saved as `rounds/stage-6.gltf` (candidate identical, 4894 tris vs 4054 stage-5, bbox height unchanged). Regression check vs stage 5: openings unchanged/regular, additions are documented features only.

## Judge reviews

Awaiting independent judge.
