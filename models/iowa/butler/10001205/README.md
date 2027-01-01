---
nrhp_ref: '10001205'
name: McBride, Charles H. & Theresa H., Bungalow
state: iowa
county: Butler
city: Shell Rock
address: 127 E. Adair St.
gers_id: 086f542e-d452-42ed-bf7d-8c7da7f9138e
overture_version: 2
status: held
held_reason: "Below judge bar on independent re-judge (mean 3.40 < 3.5): stage-5 segmented porch arches on square columns, brick chimney, grey-brown rusticated foundation and 3/1 vertical-light sash now read, but roof mass still dominates low walls and porch identity is cramped in render; footprint too-big (11.9x8.9 m merges house+porch, width oversize vs 24 ft house), matching garage separate resource not modelled."
footprint_problem: too-big
lon: -92.5788094
lat: 42.71270795
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001205.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001205.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001205
  nomination_digitized: true
quality:
  verdict: HELD
  score: 3.40
  mean: 3.40
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: "Below judge bar on independent re-judge (mean 3.40 < 3.5): stage-5 segmented porch arches on square columns, brick chimney, grey-brown rusticated foundation and 3/1 vertical-light sash now read, but roof mass still dominates low walls and porch identity is cramped in render; footprint too-big (11.9x8.9 m merges house+porch, width oversize vs 24 ft house), matching garage separate resource not modelled."
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-3 stage-5; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.5788094
  lat: 42.71270795
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000c59107220b2557c0b235b6323c5b4540b24ef0a80c2557c0364e5480395b4540423d224b0b2557c0b4a382d4375b4540548039c4092557c02f8be4863a5b4540c59107220b2557c0b235b6323c5b4540
  bbox: [-92.5788977, 42.7126413, -92.5787211, 42.7127746]
publishable: false
---

# 10001205 - McBride, Charles H. & Theresa H., Bungalow

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix, = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photographs. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in (including any
reassignment noted below). Status: **held** (stage-5 independent re-judge mean 3.40, HELD; independent judge 2026-12-31, mean 3.10, HELD; see JUDGE.md).

## Evidence and match

Nomination Section 7 + figures/photos in Text PDF viewed (Photos PDF not digitized separately): 1919, 24x36 ft elongated gable-front rectangular plan, separate subordinated gable-front porch, weatherboard walls, asphalt roof, rusticated concrete-block raised foundation, broad eaves/carved rafter tails/knee brackets, Craftsman 3/1-4/1 sash, off-centre facade entrance with flanking windows, east sidewall two double window sets + single, west shallow square bay + full-length living window, brick chimney east of ridge about two-thirds back, porch square-cut weatherboard columns with rounded arches on three sides and solid weatherboard rail, fronts southwest, matching garage behind (separate resource).

REASSIGNED from top candidate fbafc8b4 (165 m2 bent polygon NW, too large for 80 m2 house) to candidate 086f542e named Shell Rock Historical Museum in Overture (the bungalow opened as the society museum; nomination current function museum), 11.9x8.9 m rectangle on the SW-NE axis (front SW), house+porch merged and width oversize; garage footprint 26365381 NE behind is the separate matching garage, not modelled. footprint_problem: one-of-several.

Footprint: Overture 2026-12-16.0 GERS `086f542e-d452-42ed-bf7d-8c7da7f9138e` v2.
Anchor is the footprint ring vertex-mean (-92.5788094, 42.71270795),
embedded in `sculpt.py` as FOOTPRINTS + WKB. NPS Text/Photos fetched
cache-first, sequentially paced, no 429. Mapillary not needed.
Photos PDF not digitized separately (placeholder returned); photographs/figures inside the Text PDF were viewed instead.

## Stages

1. Massing/roof from footprint axis and nomination dimensions.
2. Openings/features: regular rectangular window/door openings (no
   fan-triangulated window polys), tower/bay/porch/dormer features as noted.
3. Materials/refinement: wall baseColorFactor written with texture,
   foundation/cornice/bands/brackets and silhouette finials checked
   (spire/finial vs statue).

## Gaps

held pending re-judge (stage-5); reassigned to named museum footprint, garage is a separate listed resource not modelled; footprint rectangle 11.9x8.9 m vs house 11.0x7.3 m plus porch, so width oversize and porch merged; heights photo-estimated.

## Independent judge (2026-12-31, Iowa W2-3)

Mean 3.10 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 3.0) — **HELD**, status `held`, publishable: false, footprint_problem: `too-big`. Identity/axis sound: reassignment to the named Shell Rock Historical Museum footprint is defensible, gable-front house with separate subordinated gable porch to the SW, shallow square bay, off-centre entrance with flanking windows, sidewall double sets, basement windows and chimney about two-thirds back all present. Largest discrepancy: the porch's signature rounded arches on three sides and square-cut weatherboard columns read as a solid arch band on round columns, and the brick chimney/foundation render pale, so the Craftsman porch/foundation identity is weak in the render; roof mass dominates the low walls. Full critique/fix instructions in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Segmented rounded porch arches on three sides (3 front bays + 2 bays each side) between SQUARE-cut weatherboard columns, solid arch band replaced by thin frieze; brick-red accent so chimney renders brick (sash stays dark), rusticated foundation/porch base in grey-brown roof material (was pale trim), Craftsman 3/1 sash with vertical lights in the upper sash only. Roof pitch/eave kept (broad eaves are documented; ridge/eave unchanged). Regular rectangular windows kept; wall baseColorFactor written (stage>=3). Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png` and viewed: arches/square columns, brick chimney and dark foundation read. Status remains **held** pending independent re-judge; quality scores unchanged (mean 3.10); footprint_problem `too-big` (garage still unmodelled, separate resource).

## Re-Judge (stage-5, 2026-12-31)

Independent re-judge mean **3.40**, verdict **HELD**, status `held`, publishable: false, footprint_problem `too-big` (footprint_fit 3.0). Scores massing/openings/features/materials/footprint: 3.5/3.5/3.5/3.5/3.0. See JUDGE.md Re-Judge section.
