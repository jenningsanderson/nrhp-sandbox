---
nrhp_ref: '81000233'
name: Decatur County Courthouse
state: iowa
county: Decatur
city: Leon
address: 9th St.
gers_id: f40fdcd4-eeb0-4d76-bc4b-c413d87eac93
overture_version: 2
status: finished
held_reason: null
footprint_problem: none
lon: -93.74639733
lat: 40.74069015
eave_height_m: 13.2
total_height_m: 25.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000233.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000233.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000233
  nomination_digitized: true
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 4.0}
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W2-3 stage-3; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.74639733
  lat: 40.74069015
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000011000000a69311bcc66f57c02ca7f397cc5e444005b353bdc66f57c0e6b8aef3ca5e44403c702942c56f57c0277a2af1ca5e444037d03241c36f57c03fbcf8ecca5e4440a2105c40c36f57c0a99ac530cc5e4440f00c6487c26f57c0801b182fcc5e444031cedf84c26f57c007697c15cf5e4440084f3283c26f57c000169e3cd15e4440c645ff15c36f57c095d5743dd15e44409cc65114c36f57c0d6becaebd25e444030213020c56f57c0be7cfcefd25e4440069c4aabc66f57c0117b57f3d25e444065bb8cacc66f57c095038761d15e4440d0e11060c76f57c0bf823463d15e4440f960be61c76f57c03d7c3e6fcf5e4440ed3fd763c76f57c0c166ca98cc5e4440a69311bcc66f57c02ca7f397cc5e4440
  bbox: [-93.7465448, 40.7405678, -93.7462471, 40.7408127]
publishable: true
---

# 81000233 - Decatur County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photographs. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in (including any
reassignment noted below). Status: **finished** (independent judge 2026-12-31, mean 3.50, PASS; see JUDGE.md).

## Evidence and match

Nomination/inventory + Photos viewed (west and south elevations): 1908 Renaissance Revival courthouse, brick with stone trim, Corinthian-type pilasters, very wide cornice with dentils and egg-and-dart moulding on first/second floors, prominent clock tower, modified Gibbs surrounds on second/third-story windows, raised stone basement, grouped windows, central pedimented south facade and west entrance pavilion in photo, square tower with arched belfry openings, clock faces, domed cupola and finial spike.

Kept top candidate f40fdcd4: named Decatur County Courthouse in Overture, point-in-footprint, detailed 25.1x27.1 m cruciform/pavilion outline, 608 m2, height 11.1 m. footprint_problem: none.

Footprint: Overture 2026-12-16.0 GERS `f40fdcd4-eeb0-4d76-bc4b-c413d87eac93` v2.
Anchor is the footprint ring vertex-mean (-93.74639733, 40.74069015),
embedded in `sculpt.py` as FOOTPRINTS + WKB. NPS Text/Photos fetched
cache-first, sequentially paced, no 429. Mapillary not needed.
Photos PDF viewed.

## Stages

1. Massing/roof from footprint axis and nomination dimensions.
2. Openings/features: regular rectangular window/door openings (no
   fan-triangulated window polys), tower/bay/porch/dormer features as noted.
3. Materials/refinement: wall baseColorFactor written with texture,
   foundation/cornice/bands/brackets and silhouette finials checked
   (spire/finial vs statue).

## Gaps

held pending judge; named footprint fits, tower/dome heights photo-estimated, Gibbs surrounds and egg-and-dart cornice simplified to trim bands/pilasters.

## Independent judge (2026-12-31, Iowa W2-3)

Mean 3.50 (massing/roof 3.5, openings/bays 3.0, features 3.5, materials/color 3.5, footprint fit 4.0) — **PASS**, status `finished`, publishable: true, footprint_problem: `none`. Named, detailed cruciform/pavilion footprint fits; brick Renaissance Revival massing with raised basement, grouped windows, Corinthian pilasters, wide intermediate/main cornices with dentils, central square clock tower with belfry openings, clock faces, domed/conical cupola and finial spike (not a statue) all read against inventory/photos. Largest discrepancy: tower/cupola are squat and small vs the prominent photo tower, south pediment is a flat token slab rather than a triangular pediment, and Gibbs surrounds/egg-and-dart are simplified to trim bands/pilasters. Full critique/fix instructions in `JUDGE.md`.
