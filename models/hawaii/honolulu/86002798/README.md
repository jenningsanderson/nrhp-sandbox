---
nrhp_ref: '86002798'
name: Mendonca, J. P., House
state: hawaii
county: Honolulu
city: Honolulu
address: 1942 Judd Hillside Rd.
gers_id: b562028d-57d5-46ac-8d24-8a550da6241c
status: held
held_reason: "Mean below pass bar; turret/roof/arcade detail and inferred H-plan internal split, Section 7 truncated"
footprint_problem: none
lon: -157.8253706388889
lat: 21.30852056111111
eave_height_m: 6.7
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002798.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002798.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002798
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: none
  held_reason: "Mean below pass bar; turret/roof/arcade detail and inferred H-plan internal split, Section 7 truncated"
  review_status: "independent re-judge after stage-5 fix (rejudge-5.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.8253706388889
  lat: 21.30852056111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000339de79968ba63c06f4d15e7034f35401a6f867669ba63c0995c31c8024f3540bb21325169ba63c04976b691fc4e354038fb5e9e69ba63c085a80c2dfc4e3540a35291af69ba63c0d139e40bff4e35402cc0d2546aba63c0fba42435fe4e3540525f96766aba63c0f8d4fbd7034f3540e1890fa26bba63c03497c052024f3540ea57df656bba63c0a515df50f84e3540b827a3256aba63c02dc59ff2f94e35408e7ae3ff69ba63c066660badf34e35401be54f0a69ba63c07d467dedf44e354083177d0569ba63c0242fc61bf44e35404bb1a37168ba63c0b2cf08dbf44e3540d65d8f7868ba63c0583c5002f64e3540b32b88dc67ba63c00b5751cdf64e3540fd2d01f867ba63c02c91555bfb4e354068f8606368ba63c0a95615d0fa4e3540339de79968ba63c06f4d15e7034f3540
  bbox: [-157.8256388, 21.3084057, -157.8251784, 21.3086533]
publishable: false
---

# 86002798 - Mendonca, J. P., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD (see JUDGE.md), re-judge pending after fix rounds.

## Evidence

Two-story reinforced-concrete Spanish Mission Revival H-plan mansion, blue tile hip roof with overhanging eaves/carved exposed rafters, stucco walls, round-arched openings and 5-bay arcaded front/rear lanai with Tuscan columns, second-story balconies with wrought-iron railings, turret (spiral stair) at Diamond Head wing intersection with band/cartouches and long 40-light round-arch window, exterior chimney, five 26-light clerestory windows. Photos 1-3 viewed (front elevations looking NE/N; interior fireplace). Section 7 OCR truncates mid-description; photo+text used.

## Match decision

Chosen b562028d (nearest, 16.8 m, score 23.2, 766.1 m2 OSM house footprint, 43.6x29.4 m in 10-deg frame). Nearest <=25 m with strong convergence: by far the largest/most complex house footprint near the point, matching the H-plan mansion; next candidates are ordinary 260-393 m2 houses. Outline includes stepped wing masses; turret/arcade placement inferred, hence held.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/turret features.
3. Materials/refinement: trim bands, columns/brackets/rails, palette.
5. Fix round (judge HELD, mean 3.20; verdict stays HELD pending independent re-judge): both tall white chimney stacks with gabled tile caps added (fireplace stack Ewa side of central block, exterior chimney on the Diamond Head wing; small west-block chimney removed); turret enlarged/raised so the round tower and conical cap clear the wing roof, with band, cartouched insets and the long 40-light window; deeper eaves; tall narrow round-arch wing windows; rear 5-bay arcade/balcony and five clerestory windows made legible; Ionic inset-balcony columns added; blue tile desaturated. Eave 6.7 m, total 13.0 m (turret cap).

6. Fix round (judge HELD, mean 3.20; verdict stays HELD pending independent re-judge): turret enlarged (r 3.0) and shifted clear of the Diamond Head wing roof, cap total 13.4 m, band/cartouches/long window moved with it; exterior chimney relocated onto the wing face (was buried in its roof) and both stacks raised; hip insets reduced and ridges raised so roofs read as tile hips, not flat slabs; blue tile further desaturated.

## Palette / heights

Eave 6.7 m, total 9.9 m (estimated from nomination storeys/photos; no Overture height).

## Gaps

complex footprint; arcade/turret placement inferred from nomination+photos, Section 7 truncated in digitized text. Footprint problem: complex stepped outline; H-plan wing/arcade/turret split inferred within footprint.
