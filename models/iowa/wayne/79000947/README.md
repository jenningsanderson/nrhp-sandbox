---
nrhp_ref: '79000947'
name: Tedford, W. H., House
state: iowa
county: Wayne
city: Corydon
address: 312 S. West St.
gers_id: 69807a95-9ba8-453f-8dcd-c9716d31ec15
status: held
held_reason: "Stage-5 fix verified in render: 1918 SW addition is now pale clapboard with a flat wide-eaved slab roof and five-window band tight below the eaves, restoring brick-vs-frame contrast vs nomination photo 5. Still held: addition slab/volume is oversized and cream-dominant, east porch spindle/frieze and blind triangular dormers/deck balustrade remain token vs photos 1/3, and the unexplained SE lobe of the merged outline remains unmodelled, so footprint fit stays below gate."
footprint_problem: one-of-several
lon: -93.32363563
lat: 40.75680206
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000947.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000947.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000947
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: one-of-several
  held_reason: "1918 SW addition renders as a large brick block with a pyramidal hip roof; nomination/photos show a two-storey frame/clapboard addition with flat roof, wide eaves and a five-window band directly below the eaves. It dominates the west silhouette and erases the brick-vs-frame contrast. Merged outline also has an unexplained SE lobe left unmodelled."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.32363563
  lat: 40.75680206
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000d000000f10cbf40b55457c06420cf2edf6044402194f771b45457c04cde0033df604440f10f5b7ab45457c003209331e360444085af54bcb65457c07465ab26e36044407f935cb4b65457c034ca445bdf6044409c470f8db85457c0cf8e0a52df604440546a9b87b85457c030890edcdc60444002898109b75457c0d685c4e2dc604440f6679a0bb75457c0d0f0660dde6044400e373badb65457c0fa6f140fde60444085984baab65457c01e1e1db2dc604440748fb63bb55457c0c51ad3b8dc604440f10cbf40b55457c06420cf2edf604440
  bbox: [-93.3237641, 40.7567351, -93.3235135, 40.7569334]
publishable: false
---

# 79000947 - Tedford, W. H., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held, HELD**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (no 429)
and read/viewed as noted below.

## Evidence (nomination Section 7 / inventory description read; photos viewed)

- Section 7: 1887 bracketed Italianate, brick walls/foundations, stone water table; two-storey main block + 15x20 ft rear kitchen wing; north two-storey rectangular bay 16 ft wide; south single-storey polygonal bay with bracketted pentroof; porch full east front wrapping NE corner to the bay, slender chamfered posts, spindle balustrade, pendant brackets, perforated frieze, north porch screened; east front three bays, entrance right of centre, segmentally arched openings with moulded metal keystone hoods and narrow sills; hipped roof with deck and wrought-iron balustrade, paired pendant brackets, modillions, white-painted brick cornice frieze; small blind triangular dormers east+north with incised panels; 1918 two-storey frame SW addition, narrow clapboards, flat roof wide eaves, band of five windows below eaves, entrance flanked by paired sash; hipped-roof garage SW does not contribute (not modelled).
- Photos 1-6 viewed: east front + porch, north bay/screened porch wrap, south polygonal bay, SW addition band windows and entrance, garage.

## Match decision

Top candidate `69807a95` accepted: point-in-footprint, score 90.0, 291.5 m2. **footprintProblem: complex merged polygon (21.1x21.9 m) combining main block, north bay, east/NE porch, rear kitchen wing and 1918 SW addition, plus an unexplained SE lobe (x -1..6, y -7.4..-4 in anchor-local metres) left unmodelled rather than invented; main/porch wall split (porch roof to outline east edge) estimated from photos. Anchor unverified.**

## Stages

1. Massing: main block + north bay + kitchen wing, hipped roofs/deck, south polygonal bay, 1918 SW addition flat roof, east+NE porch with posts.
2. Openings/features: east three-bay front, entrance, north bay and south bay windows, addition five-window bands and paired-sash entrance, screened north porch, blind triangular dormers.
3. Materials/refinement: stone water table, white cornice frieze, brackets/modillions, spindle balustrade, porch frieze, deck balustrade; brick texture. Candidate = stage 3, HELD.

## Palette / heights

Red-brown brick, white trim, dark hipped roofs. Eave 7.6 m, deck 9.95 m, balustrade/chimney 10.2 m; porch 3.55 m, addition 6.55 m (photo proportion).

## Gaps

- SE footprint lobe unexplained/unmodelled (see footprintProblem); may be later addition or ML merge.
- 1918 addition is frame/clapboard, rendered in light trim material with coursing lines (stage 5); no separate clapboard texture in the shared material set.
- Perforated porch frieze and incised dormer panels approximated as bands/panels, no lettering/pattern.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 2.80 (massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 2.5, footprint fit 2.5); footprint_problem: one-of-several; status: held. Largest discrepancy: 1918 SW addition renders as a large brick block with a pyramidal hip roof; nomination/photos show a two-storey frame/clapboard addition with flat roof, wide eaves and a five-window band directly below the eaves. It dominates the west silhouette and erases the brick-vs-frame contrast. Merged outline also has an unexplained SE lobe left unmodelled. Fixes: Rebuild addition flat-roofed, light clapboard (separate material), wide eaves, five-window band tight under eaves and paired-sash entrance; resolve or explicitly retain SE lobe; strengthen east porch spindle/frieze and segmental keystone hoods, blind triangular dormers and deck balustrade. Regression/detail: East three-bay rhythm and porch wrap are regular; no invented tower/spire. Detail errors are addition roof/material and token porch ornament, not window irregularity (render triangulation over glazing not counted). Full review in `JUDGE.md`.

## Stage 5 fix (held pending re-judge)

1918 SW addition rebuilt as light clapboard (trim material + coursing lines, no longer brick wall material) with an unmistakably flat, wide-eaved slab roof and the five-window band raised tight directly below the eaves on south and west, paired-sash entrance retained. The unexplained SE footprint lobe is explicitly retained unmodelled rather than invented (footprint_problem normalised complex -> one-of-several). Rebuilt `sculpt.py` (clean, no arguments) to `candidate.gltf`, saved as `rounds/stage-5.gltf`, and re-rendered `render.png`. Status remains **held** with the stage-3 judge scores above unchanged; this round addresses the judge's largest discrepancy and awaits independent re-judge (no new score claimed).

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 3.10 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.5); footprint_problem: one-of-several; status: held; publishable: false. Prior mean 2.80 (+0.30). Largest discrepancy: Stage-5 fix verified in render: 1918 SW addition is now pale clapboard with a flat wide-eaved slab roof and five-window band tight below the eaves, restoring brick-vs-frame contrast vs nomination photo 5. Still held: addition slab/volume is oversized and cream-dominant, east porch spindle/frieze and blind triangular dormers/deck balustrade remain token vs photos 1/3, and the unexplained SE lobe of the merged outline remains unmodelled, so footprint fit stays below gate. Fixes: Shrink/thin addition slab and warm clapboard tone; strengthen porch posts/spindle/frieze, keystone hoods, triangular dormers and deck balustrade; resolve SE lobe (model if evidenced, otherwise keep explicit scope-out and accept fp<3). Regression/detail: No regression: east three-bay rhythm, porch wrap, south polygonal bay and hip/deck silhouette retained; windows regular, no invented tower/spire. Addition roof/material error corrected, not over-complicated. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge.
