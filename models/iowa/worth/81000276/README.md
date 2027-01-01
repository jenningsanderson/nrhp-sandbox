---
nrhp_ref: '81000276'
name: Old Worth County Courthouse
state: iowa
county: Worth
city: Northwood
address: 921 Central Ave.
gers_id: f79df8c0-0b4d-4335-9ffa-01c6c53aa80a
status: held
held_reason: "Below judge bar (mean 3.00) and footprint fit 2.5 at stage-5 re-judge: gabled front vestibule not readable in render, one chimney clear vs two in photo, bays compressed; footprint main block only (too-small, vestibules absent from outline)."
footprint_problem: too-small
lon: -93.21870363
lat: 43.44376705
eave_height_m: 8.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000276
quality:
  verdict: HELD
  mean: 3.00
  scores: {massing_roof: 3.5, openings_bays: 3, features: 2.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-small
  held_reason: "Below judge bar (mean 3.00) and footprint fit 2.5 at stage-5 re-judge: gabled front vestibule not readable in render, one chimney clear vs two in photo, bays compressed; footprint main block only (too-small, vestibules absent from outline)."
  review_status: "independent re-judge 2026-12-31 (did not sculpt) stage-5 HELD mean 3.00 (prior stage-3 HELD 2.90)"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.21870363
  lat: 43.44376705
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12 extract
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000002bb693d2fd4d57c0a8ea7992cfb84540712b73a9004e57c0132ba391cfb84540dc6b9ca8004e57c033e02c25cbb84540cc9651d1fd4d57c0c89f0326cbb845402bb693d2fd4d57c0a8ea7992cfb84540
  bbox: [-93.2187904, 43.4436995, -93.2186168, 43.4438346]
publishable: false
---

# 81000276 - Old Worth County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos where digitized. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here.
Status: **held** (independent re-judge 2026-12-31, stage-5 mean 3.00, HELD; prior stage-3 HELD 2.90; see JUDGE.md). Mapillary not used (nomination text/photos sufficient, or photos not digitized and text detailed for 07000347).

## Evidence (nomination description read; photos viewed where digitized)

1880 Italianate brick courthouse (Simon Larsen), masonry load-bearing, converted school 1892, museum; front and side entrance vestibules added 1920s. Photo: 2 storeys over raised pale basement, low hip/flat roof with wide eaves, segmental-arched tall sash 4 bays on side, 3 bays front, 1-storey gabled vestibule projecting at front, two brick chimneys, stone lintel banding. No tower.

## Match decision

Top candidate kept: 3.9 m from point, 14x15 m square block matching photo 2-storey Italianate mass; adjacent fa64c5f0 similar size rejected as farther (16.3 m) with no name/address convergence. No reassignment. **footprint_problem: too-small** (prose in held_reason).
Anchor = footprint ring vertex-mean (-93.21870363, 43.44376705),
unverified, never the NRHP point.

## Stages

1. Massing/roof on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch/gothic openings per evidence,
   bay rhythm regularised where elevations unphotographed.
3. Materials/refinement: bands/cornice/foundation, palette below.
   Candidate was stage 3; independent judge HELD mean 2.90 (JUDGE.md).

## Palette / heights

Wall [0.48, 0.26, 0.2, 1], roof [0.28, 0.27, 0.26, 1], accent [0.18, 0.22, 0.26, 1], texture brick.
Wall material carries baseColorFactor (stage-3 write) so brick/wood does not
render pale. Eave 8.8 m, total 9.6 m (documented size /
photo proportion).

## Gaps

Stage-5 fix built, pending independent re-judge; footprint is main block only (too-small: 1920s vestibules absent), west vestibule modelled beyond outline, front orientation inferred from photo.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 2.90 (massing/roof 3, openings/bays 3, features 2.5, materials/color 3.5, footprint fit 2.5); footprint_problem `too-small`. Full review in `JUDGE.md`. Brick 2-storey block, raised pale basement, segmental-arched tall sash, banding and two chimneys (script) match photo. Largest discrepancy: roof — render is a steep pyramid, photo shows low hip/flat roof with wide eaves and chimneys near ridge ends; plus vestibule (prominent gabled 1-storey projection in photo) is on far side/not readable in render and side bay rhythm is compressed vs photo. Fix round: flatten hip, widen eaves, verify vestibule orientation/scale against photo, restore bay count.

## Stage-5 fix (held pending re-judge)

Flattened roof to a low hip (eave 8.8 m to 9.35 m, inset 6.3) with near-flat deck slab/coping and wide eaves (0.95 m overhang + trim eave fascia band), replacing the steep-pyramid read. Side elevations restored to 4 regular arched bays, front (west) 3 bays with lower flanks; west vestibule enlarged (to u=-9.9, 5.2 m wide, gable 5.45 m) with larger arched entrance, side windows and steps (orientation retained as inferred west front). Chimneys moved to near ridge ends (±3.9, 0). Footprint remains too-small (vestibules outside outline). Regular window sizes/heights kept throughout; wall material carries baseColorFactor (texture/wall colour from stage 3, write stage 5). Rebuilt `candidate.gltf` = `rounds/stage-5.gltf` (byte-identical, cmp-checked) and re-rendered `render.png`. Scores above are the stage-3 judge scores, unchanged; no new score claimed pending independent re-judge.
