---
nrhp_ref: '75000006'
name: Douglas, George, House
state: rhode-island
county: Washington
city: North Kingstown
address: S of Allenton at Tower Hill and Gilbert Stuart Rds.
gers_id: 43c33bda-e09f-4f3d-beb5-e2b302c916d4
overture_version: 1
status: finished
lon: -71.46232487
lat: 41.52173118
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000006.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000006.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000006
sculpt: sculpt.py
anchor:
  lon: -71.46232487
  lat: 41.52173118
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000000bb43ba498dd51c04cd246bfc7c244404dbd6e1198dd51c0ad8493d9c5c24440716b77b496dd51c00bcf4bc5c6c244403c86c77e96dd51c035689e12c6c24440788a0bf695dd51c0be79bb6fc6c244409b60ee4996dd51c09a6f8e84c7c24440725aa61595dd51c05ec76e55c8c24440b9aa477595dd51c0b7685c93c9c24440305173a895dd51c0e0b9f770c9c244401f2b9db495dd51c05d65129ac9c24440dd7d8e8f96dd51c00aaf6e06c9c244402444f98296dd51c08d0354ddc8c2444018f2632797dd51c03a7bc26dc8c2444047bb1b5597dd51c075ef9705c9c24440a0bbc91498dd51c0edaf6884c8c24440faa70afc97dd51c05e995c31c8c244400bb43ba498dd51c04cd246bfc7c24440
  bbox:
  - -71.4624415
  - 41.5216629
  - -71.4622244
  - 41.5217774
publishable: true
held_reason: null
review_status: sculptor only - awaiting independent judge; no score claimed
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 657db26d-d1c2-4e99-81c7-1f9e3141e4a5
  judge_agent: c70a1f7a-0aba-4428-a1e6-4773c57f6d10
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000006 — Douglas, George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- 1738 compact timber-framed clapboarded (later shingled over) 2.5-storey gable-roofed house, end chimney, mortared fieldstone foundation, three bays wide and deep, nearly square plan; massive fieldstone north-end chimney with exterior beehive oven protruding at first floor, stepped/sloped topping, dated stone 1738.
- Pilastered pedimented doorway at northern end of west elevation, plain corner/fascia boards, protruded six-over-nine windows with flat enframements; rear/south-east one-storey ells and later woodshed/garage extensions. Photos p.1 (general, dark shingled gable front, low east ell) and p.3 (stone chimney/oven detail) viewed.

## Match decision

Chosen 43c33bda score 37.8 (>=34) dist 2.2m area 116.7m2; rejected cbc8bd25 (17.1, 22.9m, 51.7m2) as neighbour/outbuilding. Footprint includes rear ells, modelled subordinate.
Chosen GERS 43c33bda-e09f-4f3d-beb5-e2b302c916d4 (Overture version 1, score 37.8,
dist 2.2m, area 116.7m2). Anchor = footprint ring vertex-mean
(-71.46232487, 41.52173118), never the NRHP point (-71.46221678199998, 41.52171991800003).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Main eave 6.0m/ridge 8.8m, chimney 9.2m from 2.5 storeys and photo; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text. No
Mapillary imagery used, so no Mapillary attribution applies.

## Judge reviews

# 75000006 — Douglas, George, House — Independent Judge

Final scores: 4/3.5/3.5/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: The massive north-end fieldstone chimney is a plain oversized slab with a crude cone for the beehive oven, lacking stepped/sloped topping.
footprintProblem: none

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores are massing/openings/features/materials/footprint, 0.5 steps, 1-5. Independent judge; sculpt.py/README.md not edited. Evidence: README match decision, nomination Section 7 text and main photo(s) in cache-washington-3, render.png.

## Justification

- Massing 4: compact nearly-square 2.5-storey gable block, three bays wide/deep per Section 7, with low rear ell subordinate as in photo p.1.
- Openings 3.5: tall six-over-nine-type sash in three-bay rhythm and pedimented west doorway at north end present; some elevations inferred and ell windows generic.
- Features 3.5: end chimney, protruding oven mass, pilasters/pediment slab and ell chimney present; oven cone and chimney cap slab are crude, dated 1738 stone/stepped topping not legible.
- Materials 3.5: dark shingle over clapboard and stone-grey accent match dark photo elevations and fieldstone foundation/chimney.
- Footprint 3.5: strong match (score 37.8, 2.2 m); footprint includes rear ells modelled subordinate, acceptable.

## Regression / detail pass

No over-complication; regular three-bay sash kept regular. Oven cone is a simplification, not an invented silhouette feature.

## Concrete fixes

1. Step/slope the chimney topping and replace oven cone with a rounded beehive protrusion at first-floor level.
2. Add flat dated-stone plaque block on chimney front and deepen doorway pediment.
3. Differentiate ell cladding/roof slightly from main block.
