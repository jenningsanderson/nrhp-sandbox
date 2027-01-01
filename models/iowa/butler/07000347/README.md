---
nrhp_ref: '07000347'
name: Netcott--Pfeiffer House
state: iowa
county: Butler
city: Parkersburg
address: 206 Buswell St.
gers_id: 895277c5-70c9-4550-b7b2-1b81e2d7b2a9
status: held
held_reason: "Below judge bar (mean 3.00) and footprint fit 2.0 at stage-5 re-judge: stained-glass transoms/tall front door not readable, porch ornament simplified, paint assumed (photos not digitized); footprint wrong-shape E-W strip vs documented house + N/S porches."
footprint_problem: wrong-shape
lon: -92.79136363
lat: 42.57852795
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000347
quality:
  verdict: HELD
  mean: 3.00
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3, materials_color: 3, footprint_fit: 2}
  footprint_problem: wrong-shape
  held_reason: "Below judge bar (mean 3.00) and footprint fit 2.0 at stage-5 re-judge: stained-glass transoms/tall front door not readable, porch ornament simplified, paint assumed (photos not digitized); footprint wrong-shape E-W strip vs documented house + N/S porches."
  review_status: "independent re-judge 2026-12-31 (did not sculpt) stage-5 HELD mean 3.00 (prior stage-3 HELD 2.70)"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.79136363
  lat: 42.57852795
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12 extract
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000d6eb713aa43257c0b8b29f200c4a45408e250747a43257c0880e266a0e4a45404b13002da73257c0b15fc1470e4a4540c879ff1fa73257c0e2033bfe0b4a4540d6eb713aa43257c0b8b29f200c4a4540
  bbox: [-92.7914536, 42.578491, -92.7912737, 42.5785649]
publishable: false
---

# 07000347 - Netcott--Pfeiffer House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos where digitized. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here.
Status: **held** (independent re-judge 2026-12-31, stage-5 mean 3.00, HELD; prior stage-3 HELD 2.70; see JUDGE.md). Mapillary not used (nomination text/photos sufficient, or photos not digitized and text detailed for 07000347).

## Evidence (nomination description read; photos viewed where digitized)

1894 late Victorian Italianate double house, facing north to Hwy 57, 2-storey balloon frame, hipped roof, open front (north, ornate) and rear (south, simpler) porches, ~32x36 ft, weatherboard, asphalt shingles, brick chimney, stone/brick foundation, symmetrical duplex plan, 1x8 ft east bay window, wide bracketed eaves/frieze, corner brackets, 29 windows mostly 1/1 (paired centre E/W + upper front), large front main windows flanked by slim windows with stained-glass transoms, extra-tall front door with stained glass, 2 rear doors, 2nd-floor front door to porch roof (balustrade missing). Photos PDF not digitized; text photo captions only.

## Match decision

Top candidate kept as nearest (15.5 m, assumptive) with area 112.6 m2 matching documented 32x36 ft (107 m2), but shape/axis contradict north-facing house with N/S porches = wrong-shape. Candidates ab28ccd0 (426 m2 commercial east at intersection) and e783a519 (17.5x8.9 m strip west) rejected: size/axis worse, no name/address convergence. No reassignment. **footprint_problem: wrong-shape** (prose in held_reason).
Anchor = footprint ring vertex-mean (-92.79136363, 42.57852795),
unverified, never the NRHP point.

## Stages

1. Massing/roof on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch/gothic openings per evidence,
   bay rhythm regularised where elevations unphotographed.
3. Materials/refinement: bands/cornice/foundation, palette below.
   Candidate was stage 3; independent judge HELD mean 2.70 (JUDGE.md).

## Palette / heights

Wall [0.88, 0.84, 0.74, 1], roof [0.34, 0.32, 0.3, 1], accent [0.24, 0.3, 0.34, 1], texture wood.
Wall material carries baseColorFactor (stage-3 write) so brick/wood does not
render pale. Eave 7.0 m, total 9.8 m (documented size /
photo proportion).

## Gaps

Stage-5 fix built, pending independent re-judge; photos not digitized (text only), footprint wrong-shape (14.5x7.7 m E-W strip vs documented ~9.8x11 m + N/S porches) so documented proportions modelled centred on anchor, extending N/S beyond outline and narrower E-W; paint colour unknown, pale weatherboard assumed.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 2.70 (massing/roof 3.5, openings/bays 2.5, features 3, materials/color 2.5, footprint fit 2); footprint_problem `wrong-shape`. Full review in `JUDGE.md`. Text-only judging (photos PDF not digitized, verified). Documented proportions modelled centred on anchor: 2-storey hipped-roof house, open front/rear porches with columns/rails, wide frieze, east bay projection, front/rear doors. Largest discrepancies: footprint shape itself; openings sparse/irregular vs text's 29 windows, paired centre E/W and upper front, large front windows with stained-glass transoms and extra-tall front door not readable; ornate porch brackets/dentils simplified; chimney accent colour wrong (dark blue-grey, should be brick) and paint colour assumed pale weatherboard. Fix round: brick chimney material, denser regular 1/1 windows per text, stained-glass transom accents.

## Stage-5 fix (held pending re-judge)

Chimney colour fixed: accent palette changed from dark blue-grey [0.24,0.3,0.34] to brick-red [0.32,0.17,0.13] (only four materials exist, so sash/glass share the dark warm accent) and chimney widened/lowered (0.85 m, to 10.65 m). Windows densified to the text's 29 (about 30 modelled) at regular sizes/heights: large front windows with slim flanking windows and stained-glass transom bands, transom over the extra-tall front door, paired upper-front and paired centre E/W windows, regular rear windows. Porch brackets added. Footprint remains wrong-shape; paint colour still assumed (text only, photos not digitized). Regular window sizes/heights kept throughout; wall material carries baseColorFactor (texture/wall colour from stage 3, write stage 5). Rebuilt `candidate.gltf` = `rounds/stage-5.gltf` (byte-identical, cmp-checked) and re-rendered `render.png`. Scores above are the stage-3 judge scores, unchanged; no new score claimed pending independent re-judge.
