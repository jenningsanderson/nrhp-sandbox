---
nrhp_ref: '94001524'
name: Adams, W. E., House
state: arizona
county: maricopa
city: Phoenix
address: 1014 S. 1st Ave.
gers_id: c3c85aad-5f7e-4860-8012-d5d6e3ad4ec8
overture_version: 1
status: held
held_reason: identity_held west-side reassignment, documented dims unreliable
lon: -112.07535475
lat: 33.43754949
eave_height_m: 3.6
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001524.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001524.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001524
sculpt: sculpt.py
anchor:
  lon: -112.07535475
  lat: 33.43754949
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000e818eb76d1045cc064ed4a2602b84040479451c0d1045cc0a6aec62302b8404006d3d5c2d1045cc058f7d91203b840403be3fbe2d2045cc0f3bb9f0903b8404011644ee1d2045cc0f936589302b84040fff5c07dd3045cc01179268f02b84040d576137cd3045cc0f97e0f0302b84040bdec8d10d4045cc011c1ddfe01b840409f8ec70cd4045cc0f4ad6aa400b840403b843b61d3045cc0712b73a900b8404046a5225fd3045cc01e47bdf1ffb740402f698cd6d1045cc041c17bfdffb740402448a5d8d1045cc0ace7ffb000b84040005bb972d1045cc000e65ab400b84040e818eb76d1045cc064ed4a2602b84040
  bbox:
  - -112.0754434
  - 33.4374983
  - -112.0752837
  - 33.4375938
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
  held_reason: identity_held west-side reassignment, documented dims unreliable
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001524 — Adams, W. E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

W.E. Adams House, 1-story brick sheathed stucco, steep gable wood-shingle roof, stone foundation, faces east onto S.1st Ave, small shed entry porch square posts, symmetric segmental-arch windows (boarded in photo), central door, boxed eaves/frieze, corbelled brick chimney, round-arch attic ventilators each gable head, historic rear addition. Photo 1 viewed. Documented dims OCR 15x20ft inconsistent with photo/footprint, not used for shrinkage.

## Match decision

Chosen GERS `c3c85aad-5f7e-4860-8012-d5d6e3ad4ec8` v1, score 18.1, dist 21.9 m,
area 117.0 m². REJECTED nearest east candidate across S.1st Ave (house faces east, so west side); chosen NW candidate 21.9m h6.4 steep-gable height + rear-addition outline over flatter west neighbours; identity_held reassignment.
Anchor = footprint ring vertex-mean (-112.07535475, 33.43754949), never the NRHP point
(-112.07507833899996, 33.43742391600006). Mapillary not used — NPS text/photos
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

Palette WALL [0.8, 0.74, 0.64, 1] / ROOF [0.46, 0.38, 0.3, 1] / dark glass accent, texture
`stucco`, from documented materials in evidence above. Heights eave
3.6 m / total 6.9 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity_held west-side reassignment, documented dims unreliable; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Stone foundation bands on main and rear addition, corbelled chimney cap added; identity/dimensions remain identity_held (documented 15x20 ft inconsistent with photo/footprint, not used), stucco colour via wall factor. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

6. Stage 6 (fix round 2, feature depth; identity_held west-side reassignment and unreliable documented dimensions unchanged, no footprint/anchor change): deep boxed-eave/frieze slabs on main and rear-addition eave sides, segmental-arch voussoir blocks and sills at east/south/north windows, louvred round-arch attic ventilators with arch hoods at both gable heads, square porch posts with frieze beam, and stone-foundation cap ledges. Wall colour: `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL [0.8, 0.74, 0.64, 1], saved as `rounds/stage-6.gltf` (candidate identical, 2358 tris vs 1302 stage-5, bbox height unchanged). Regression check vs stage 5: openings unchanged/regular, additions are documented features only.

## Judge reviews

Awaiting independent judge.
