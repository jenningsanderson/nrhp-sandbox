---
nrhp_ref: '81000705'
name: Worth County Courthouse
state: iowa
county: Worth
city: Northwood
address: Central Ave. between 10th and 11th Sts.
gers_id: 91815702-14f3-4271-8682-220e164d7c8e
status: held
held_reason: "Below judge bar (mean 3.00) and footprint fit 2.0 at stage-5 re-judge: annex mass still dominates/obscures 1893 core, tower cap tray-like, subdivision estimated; footprint too-big (51x38 m merged core + annexes)."
footprint_problem: too-big
lon: -93.21791491
lat: 43.44458412
eave_height_m: 9.2
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000705.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000705.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000705
quality:
  verdict: HELD
  mean: 3.00
  scores: {massing_roof: 3, openings_bays: 3, features: 3.5, materials_color: 3.5, footprint_fit: 2}
  footprint_problem: too-big
  held_reason: "Below judge bar (mean 3.00) and footprint fit 2.0 at stage-5 re-judge: annex mass still dominates/obscures 1893 core, tower cap tray-like, subdivision estimated; footprint too-big (51x38 m merged core + annexes)."
  review_status: "independent re-judge 2026-12-31 (did not sculpt) stage-5 HELD mean 3.00 (prior stage-3 HELD 2.70)"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.21791491
  lat: 43.44458412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12 extract
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000015000000018d2d5ff24d57c04ef3e90ce7b8454019d29794f14d57c025743c0be7b8454061af0b9af14d57c04b485ae0e1b845407a7077d6ee4d57c0390b7bdae1b8454050f1c9d4ee4d57c074c1cf6ee3b845402145532ced4d57c08c039e6ae3b84540b0e83125ed4d57c0ff1b203deab8454020afacd9ef4d57c01159ff42eab84540b56e83daef4d57c0e8c5e468e9b84540e4761ecbf14d57c06543ed6de9b845401917b3caf14d57c011cfc8d6e9b84540548b8862f24d57c03b4e76d8e9b84540018d2d5ff24d57c0220038f6ecb845402385b2f0f54d57c0f27b9bfeecb8454082a4f4f1f54d57c0c3fd367aebb84540f8ffcc7bf74d57c016fc917debb845404cfe277ff74d57c02a45e169e8b84540f3bbfac2f54d57c04287af65e8b845401d3ba8c4f54d57c0baa9dc9fe6b84540cbec985ff24d57c07eed4f98e6b84540018d2d5ff24d57c04ef3e90ce7b84540
  bbox: [-93.218231, 43.4443925, -93.2175992, 43.4447325]
publishable: false
---

# 81000705 - Worth County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos where digitized. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here.
Status: **held** (independent re-judge 2026-12-31, stage-5 mean 3.00, HELD; prior stage-3 HELD 2.70; see JUDGE.md). Mapillary not used (nomination text/photos sufficient, or photos not digitized and text detailed for 07000347).

## Evidence (nomination description read; photos viewed where digitized)

1893 H.R.P. Hamilton, simplified Victorian Romanesque, solid brick on limestone base, small clockless tower primary embellishment; tall tower roof and gables removed, 2/2 sash replaced 1/1, some side/rear windows bricked in. Photo (nomination era, tower roof already gone/flat with flag): raised stone basement, 2 floors, central projecting gabled bay with large round-arched entrance, tower right of centre with paired windows and flat cap, flanking wings with rectangular sash + awnings, hip/gable roofs, large chimney left. Silhouette: flat-capped tower, NOT spire/statue.

## Match decision

Top/named candidate kept: 'Worth County Courthouse', point-in, score 115; but outline far exceeds 1893 core in photo (annexes merged) = too-big. No reassignment. **footprint_problem: too-big** (prose in held_reason).
Anchor = footprint ring vertex-mean (-93.21791491, 43.44458412),
unverified, never the NRHP point.

## Stages

1. Massing/roof on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch/gothic openings per evidence,
   bay rhythm regularised where elevations unphotographed.
3. Materials/refinement: bands/cornice/foundation, palette below.
   Candidate was stage 3; independent judge HELD mean 2.70 (JUDGE.md).

## Palette / heights

Wall [0.5, 0.29, 0.21, 1], roof [0.3, 0.28, 0.26, 1], accent [0.18, 0.22, 0.26, 1], texture brick.
Wall material carries baseColorFactor (stage-3 write) so brick/wood does not
render pale. Eave 9.2 m, total 15.0 m (documented size /
photo proportion).

## Gaps

Stage-5 fix built, pending independent re-judge; outline too-big (51x38 m merged historic core + annexes), core/annex subdivision estimated, tower position from photo, annex elevations regularised.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 2.70 (massing/roof 2.5, openings/bays 2.5, features 3, materials/color 3.5, footprint fit 2); footprint_problem `too-big`. Full review in `JUDGE.md`. Historic core elements present: flat-capped (clockless, tower roof removed — correctly not a spire) tower, central gabled bay with large round-arched entrance, brick on limestone base, chimney. Largest discrepancy: massing — huge blank-walled annex hip in foreground dwarfs/obscures the identifiable courthouse, annex openings sparse/regularised, tower cap reads as a tray. Fix round: subdivide core vs annex heights/openings from evidence, reduce annex visual weight, strengthen tower/entrance bay; footprint remains too-big until Overture redraw.

## Stage-5 fix (held pending re-judge)

Demoted annexes so the 1893 core reads: east/west annex heights 7.6->5.6 m, far-south strip 6.4->4.8 m, with dense regular annex windows (two floors, ~2.5 m rhythm on south/east/west/south-strip faces) and basement/stringcourse subdivision bands instead of blank walls. Core strengthened: tower cornice band, roof-grey flat cap slab with parapet rim (no longer a tray), paired tower windows front and east, entrance-arch trim surround. Footprint remains too-big (merged annexes) until Overture redraw; annex heights are estimated subdivision, not documented. Regular window sizes/heights kept throughout; wall material carries baseColorFactor (texture/wall colour from stage 3, write stage 5). Rebuilt `candidate.gltf` = `rounds/stage-5.gltf` (byte-identical, cmp-checked) and re-rendered `render.png`. Scores above are the stage-3 judge scores, unchanged; no new score claimed pending independent re-judge.
