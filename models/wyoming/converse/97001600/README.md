---
nrhp_ref: '97001600'
name: Jenne Block
state: wyoming
county: Converse
city: Douglas
address: 301 Center St.
gers_id: b462fd78-bf02-4098-bc51-bc05eb5cc690
status: finished
held_reason: null
footprint_problem: none; named footprint matches documented 100x26 ft and canted corner
lon: -105.3839388
lat: 42.759262
eave_height_m: 8.6
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001600.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001600.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001600
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.3839388
  lat: 42.759262
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000600000027fa7c9491585ac0a321e3512a6145403e3c4b9091585ac0c2bf081a336145400e3f49cb92585ac0ec3eb61b33614540e432c92393585ac0753c66a0326145409d6c5e3093585ac0cda090532a61454027fa7c9491585ac0a321e3512a614540
  bbox:
  - -105.3839837
  - 42.759104
  - -105.3838845
  - 42.7593722
publishable: true
---

# 97001600 - Jenne Block

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement); `candidate.gltf` equals stage 3 (hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) from the nomination-photo viewpoint and visually compared/iterated. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text+Photos; Section 7 read, photos viewed (1996, Richard Collier, north+west front, east side+south rear, west side). 1916 two-story brick commercial block, SE corner of Center/S. Third, rectangular with canted corner entry, full basement, documented 100 ft N-S x 26 ft E-W, orange-black mottled brick, corbeled soldier belt at midline, recessed canted entry with terra-cotta pediment/brackets and JJ shield parapet ornament, north entry with JENNE BLOCK 1916 panel, west centre entry, non-historic wood storefront south-west, west 1st-floor 9-over-9 windows with sidelights + one 15-over-15, north 12-over-12, awninged west 2nd-floor windows, cream terra-cotta lintel belt/entablature/cornice/coping, plain east party wall.

## Match decision / footprintProblem evidence

Top candidate b462fd78 accepted: Overture-named 'Jenne Block' (name-sim 1.00, dist 18.4 m), 29.8x8.1 m vs documented 30.5x7.9 m, canted NW corner in outline. Adjacent unnamed d6c070fa containing the NRHP point rejected — it is the neighbouring building east. footprintProblem: none material. Anchor unverified.

## Stages

1 Massing: canted-corner prism from outline, flat roof. 2 Openings/features: west/north/canted fenestration, three entries, storefront, chimney, steps. 3 Materials: terra-cotta belts/entablature/parapet/coping, sheet-metal awnings, canted pediment + shield ornament approximations. Render (NW) viewed: long awninged west facade and canted corner read correctly.

## Palette / heights

Dark mottled brick, cream terra cotta, dark sash/awnings. Eave/entablature 8.6 m, parapet coping 9.22 m, shield to ~10.05 m — photo-estimated.

## Gaps / unmodelled complex members

JJ monogram/inscription not lettered; basement grilles and east party-wall patching simplified. No Mapillary needed.

## Judge reviews

# 97001600 Jenne Block — Stage 3 Judge

Independent judge (not the sculptor), critical review against cached nomination Section 7 and photos (1996, Richard Collier), README, render.png, and sculpt.py. `candidate.gltf` verified byte-identical to `rounds/stage-3.gltf` (sha256 accb713c4b8fe31d9aac498bd11713990943557abf2aabb56b6fb59a3c54ca43).

## Evidence summary
1916 two-story brick commercial block, rectangular with canted corner entry, documented 100 ft N-S × 26 ft E-W, orange-black mottled brick, corbeled soldier belt, recessed canted entry with terra-cotta pediment/brackets and JJ shield parapet ornament, north entry with JENNE BLOCK 1916 panel, west centre entry, non-historic wood storefront south-west, 9-over-9 west first-floor and 12-over-12 north windows, awninged west second-floor windows, cream terra-cotta lintel belt/entablature/cornice/coping, plain east party wall. Named footprint 29.8 × 8.1 m with canted corner matches documented dimensions.

Identity flag: correct
footprintProblem: none

| Category | Score |
|---|---:|
| Massing | 4.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 4.5 |
| Mean | 3.6 |

Verdict: PASS

Pass-bar assessment: passes — mean 3.6 ≥ 3.5, no category below 3, footprint 4.5 ≥ 3, identity correct. Ship; remaining defects below are improvement items, not holds.

## Largest discrepancy
West-facade character: awnings render as small black slabs and windows as narrow dark slits, and the non-historic south-west storefront is absent, whereas photos show a continuous row of light striped awnings over broad multi-pane sash with a distinct storefront bay. The long block and canted corner read correctly; the facade rhythm is coarser than the real building.

## Other discrepancies
- Canted-entry terra-cotta pediment, brackets and JJ shield parapet ornament are token/absent in render; no JENNE BLOCK 1916 panel or lettering.
- Chimney is a pale block near the canted corner; photos show a brick chimney toward the far (south/east) end.
- Terra-cotta belts/entablature read, but corbeled soldier belt and coping detail are minimal; east party wall and basement grilles simplified.
- Brick colour in code ([0.42,0.27,0.20], brick texture) is correct in direction for orange-black mottled brick; pale walls in render are a texture-averaging artifact and were not scored as cream masonry.

## Fixes
Optional improvement round (not required for pass): lighten/enlarge striped awnings, widen sash with muntin division, add south-west storefront, canted pediment/shield and north panel, move/recolour chimney to brick at the documented end, and re-render the north-west photo view.
