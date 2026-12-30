---
nrhp_ref: '86002778'
nrhp_refs_all:
- '86002778'
name: House at 112 Park Street
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 112 Park St.
gers_id: 62d01dec-72f1-4b6d-9229-b51b16fccadf
status: finished
publishable: true
held_reason: null
lon: -115.35296195999999
lat: 47.59732244
eave_height_m: 3.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002778.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002778.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002778
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 15.4x10.6m rotated rectangle incl. porch; composed within envelope
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002778.py
model_file: models/montana/sanders/models-by-gers/62d01dec-72f1-4b6d-9229-b51b16fccadf.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.35296195999999
  lat: 47.59732244
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-tierc-batchc/phase1.json
  footprint_wkb_hex: 01030000000100000005000000fbb0dea895d65cc0c922a87576cc47408934e0e297d65cc004f3a15577cc47408e7b4ed598d65cc007616ef772cc47403698e19a96d65cc037d19d1672cc4740fbb0dea895d65cc0c922a87576cc4740
  bbox:
  - -115.3530782
  - 47.5972317
  - -115.3528845
  - 47.5973918
  index_anchor_offset_m: 8.95
---

# 86002778 — House at 112 Park Street

112 Park St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `62d01dec-72f1-4b6d-9229-b51b16fccadf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002778.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 15.4x10.6m rotated rectangle incl. porch; composed within envelope

## Gaps

- Palette inferred from B&W (dark siding in photo)
- Battered porch columns/lattice simplified to posts

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002778 House at 112 Park Street — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially (2s pauses) into `conflation/batch2/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/86002778.py`, footprint-rooted via `_batch2_builder.py`. No generic generator, no photo textures. Palette inferred from B&W photos + text materials (labeled in metadata).

View compared: west porch/hip/dormer vs photo looking east.

### Iteration 1 -> 2
Render1 misplaced stone stack as pole on facade and rear view; removed stack, re-aimed render, dormers retained.
Renders: render1, render2 (painter-sort artifacts on some roof/opening planes are render-only; glTF is double-sided).

### Evidence
- Text: 1-story single-siding bungalow, hipped asbestos-shingle roof, N+W casement dormers, west porch under roof w/ pier+lattice, 3-window bay w/ colored glass, north 4-window box to roofline, two stacks
- Photo looking east: deep front porch, hip roof, front dormer, dark siding, raised foundation

### Remaining gaps / flags
- Palette inferred from B&W (dark siding in photo)
- Battered porch columns/lattice simplified to posts
- Footprint: Footprint 15.4x10.6m rotated rectangle incl. porch; composed within envelope

### Independent review (render3, 2026-12-27) — publishable
Reviewer did not sculpt. Re-read cached nomination text, viewed nomination photos vs render2, fixed largest discrepancies, reran script arg 3 and viewed render3 (render3). Render2 hid the west porch (camera SE). Re-aimed WSW (photo looking east); west/north dormers were placed on the wrong roof slopes and facing wrong ways - relocated/re-faced; battered porch piers/columns, lattice skirt and steps added; north cinder-block stack added per text. Footprint 15.4x10.6m rotated rectangle incl. porch is plausible against photo/text; publishable.
