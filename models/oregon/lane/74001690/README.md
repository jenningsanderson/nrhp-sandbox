---
nrhp_ref: '74001690'
nrhp_refs_all:
- '74001690'
name: First Presbyterian Church
state: oregon
county: Lane
county_slug: lane
city: Cottage Grove
address: 216 S. 3rd St.
gers_id: e305d321-03fc-43c7-b178-3e48bbc14c0c
status: finished
publishable: true
held_reason: null
lon: -123.0647416
lat: 43.7951996
eave_height_m: 7.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001690.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001690.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001690
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 41.8x35.3m area 1112m2 merged complex incl wings/courtyard edge; NRHP
    point 15.2m away but exact address + name 1.00; composed inside envelope
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001690.py
model_file: models/oregon/lane/models-by-gers/e305d321-03fc-43c7-b178-3e48bbc14c0c.gltf
index: models/oregon/lane/index.yaml
---

# 74001690 — First Presbyterian Church

216 S. 3rd St., Cottage Grove, Lane County, Oregon.

Status **finished**. GERS `e305d321-03fc-43c7-b178-3e48bbc14c0c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001690.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 41.8x35.3m area 1112m2 merged complex incl wings/courtyard edge; NRHP point 15.2m away but exact address + name 1.00; composed inside envelope

## Gaps

- Undulating roof approximated by 3 rising shed slabs; courtyard planting/trees not modelled

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001690 First Presbyterian Church, Cottage Grove — manual review (Oregon tranche 1, sculpt 4/5)**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially to
`conflation/oregon/cache/74001690-Text.pdf` / `74001690-Photos.pdf`, text read
(pdftotext), photo pages rendered and viewed. Bespoke script
`pipeline/manual/74001690.py` via `_oregon_builder.py` + `_or4_helpers.py`,
rooted in Overture footprint/GERS `e305d321-03fc-43c7-b178-3e48bbc14c0c`. No generic generator, no photo textures.

View compared: NE view. Matched: Belluschi low nave rising east, coloured chancel glass, courtyard redwood bell tower, flat wings, board-batten.

### Iteration 1 -> 2
nave walls raised to roof slabs (hollow look), wing slabs. Renders: render1, render2 (render2 viewed
against nomination photos; painter-sort diagonal shading on flat slabs is
render-only, glTF is double-sided).

### Remaining gaps / flags
undulating roof = 3 rising slabs; point 15.2m from footprint, exact address/name. Evidence, footprint mismatch and provenance in packet
`models/oregon/by-gers/e305d321-03fc-43c7-b178-3e48bbc14c0c/metadata.json` (iterations=2).

### Independent review (render3) — publishable
Reviewer did not sculpt. Cache nomination Text read (pdftotext) + Photos pages rendered/viewed + render2 viewed. Largest: muddy dark palette vs grey board-and-batten/warm roof photo; large chancel glass flat pink slab. Fixed: wall/roof warmed/lightened, chancel window mullion grid. Render3 viewed vs NE photo (low nave rising east, courtyard bell tower). Remaining: undulating roof = 3 rising slabs; point 15.2m from footprint (exact address/name 1.00); planting not modelled.
Metadata iterations=3, renders render1-3.
