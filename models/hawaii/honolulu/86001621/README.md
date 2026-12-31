---
nrhp_ref: '86001621'
name: Eyman, Jessie--Judson, Wilma, House
state: hawaii
county: Honolulu
city: Honolulu
address: 3114 Paty Dr.
gers_id: 0f00b29c-c9e8-4b55-887b-81740bcbcc78
status: held
held_reason: "ML solid rectangle vs documented U-plan, adjacent candidate may be part of complex; pale walls/roof form still below bar"
footprint_problem: wrong-shape
lon: -157.8008605
lat: 21.311485
eave_height_m: 4.1
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001621.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001621.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001621
quality:
  verdict: HELD
  mean: 2.70
  scores: {massing_roof: 3.0, openings_bays: 2.5, features: 3.0, materials_color: 2.5, footprint_fit: 2.5}
  footprint_problem: wrong-shape
  held_reason: "ML solid rectangle vs documented U-plan, adjacent candidate may be part of complex; pale walls/roof form still below bar"
  review_status: "independent re-judge after stage-5 fix (rejudge-5.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.8008605
  lat: 21.311485
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f5f6e7a2a1b963c094675e0ebb4f35402b6c06b8a0b963c0bb0d6abfb54f35402b137ea99fb963c009fce1e7bf4f3540f59d5f94a0b963c0e355d636c54f3540f5f6e7a2a1b963c094675e0ebb4f3540
  bbox: [-157.800981, 21.311367, -157.80074, 21.311603]
publishable: false
---

# 86001621 - Eyman, Jessie--Judson, Wilma, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD (see JUDGE.md), re-judge pending after fix rounds.

## Evidence

Single-story frame U-plan house, double-pitched hipped Hawaiian roof, board-and-batten siding, enclosed L-shaped lanai + living room in main body above grade over latticed basement, sliding plate-glass lanai windows, pair of 12-light sliding living-room windows, 10-light French doors to rear court, 6x6 double-hung bedroom sash, lava-rock fireplace chimney, maid/garage wing. Photos 1-3 viewed (looking E at garage/living room; interiors).

## Match decision

Chosen 0f00b29c (nearest, 6.1 m, score 33.9, 319.3 m2 ML rectangle 21.9x14.8 m at 52 deg). Second candidate 42993ead (10.6 m, 597.7 m2) rejected as the modelled footprint: oversize for the single-story main body and likely neighbouring/merged mass SE of the NRHP point; if it is part of the U-plan complex the chosen footprint is partial, hence held. No candidate reaches score 34; nearest <=25 m with size/plan convergence is the basis.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/turret features.
3. Materials/refinement: trim bands, columns/brackets/rails, palette.
5. Fix round (judge HELD, mean 2.50; verdict stays HELD pending independent re-judge): true double-pitched Hawaiian hips (flared lower tier, deep eaves, steep upper tier, separate peaks for main body, wings and the newly modelled maid/garage wing with open garage bay south of the dining/kitchen wing, beyond the partial ML rectangle); dark board-and-batten walls actually applied (wall colour) with battens and light trim; front glass shrunk to sliding lanai panels + paired 12-light windows; French/Dutch/courtyard doors put on the court-facing walls (segment direction fixed); lava-rock chimney enlarged; white court slab/rail replaced with a dark court surface. Eave 4.1 m, total 7.3 m.

6. Fix round (judge HELD, mean 2.50; verdict stays HELD pending independent re-judge): roof lightened a tone so the double-pitch break reads against dark board-and-batten; light eave fascia + pitch-break line and sill/head trim on the primary facade; battens toned off the wall; lava-rock chimney enlarged (w 1.9, total 8.4 m); court surface re-toned from black slab to roof tone; open garage bay given dark recess + lintel; stage parameters removed from write_model (clean final script).

## Palette / heights

Eave 4.1 m, total 6.4 m (estimated from nomination storeys/photos; no Overture height).

## Gaps

ML solid rectangle vs documented U-plan; adjacent candidate may be part of complex; identity by nearest+convergence only. Footprint problem: partial-or-merged ML rectangle; U-plan courtyard not in footprint, adjacent 42993ead may be part of complex.
