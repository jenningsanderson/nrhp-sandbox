---
nrhp_ref: '83002172'
nrhp_refs_all:
- '83002172'
name: Hollywood Theatre
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4122 NE Sandy Blvd.
gers_id: 488a6843-6957-4814-815d-7a034edf161c
status: finished
publishable: true
held_reason: null
lon: -122.62074153333333
lat: 45.535445691666666
eave_height_m: 10.8
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002172
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/83002172.py
model_file: models/oregon/multnomah/models-by-gers/488a6843-6957-4814-815d-7a034edf161c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.62074153333333
  lat: 45.535445691666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000c0000005994c8f4baa75ec0da37f7578fc446408e03af96bba75ec0db0f1da78dc44640410a4389bba75ec0cabed0c88cc4464065ccb804bba75ec0cabed0c88cc4464065ccb804bba75ec02722b2fe85c4464059631a97bba75ec08025fcf785c446400b81b79bbba75ec05d55511784c446402f5a3629bba75ec05d55511784c44640ca1efc1fbba75ec0d5ed47e581c4464009217b18b5a75ec0d5ed47e581c44640d380e618b5a75ec0312999f793c446405994c8f4baa75ec0da37f7578fc44640
  bbox:
  - -122.6208257
  - 45.5352141
  - -122.6204282
  - 45.5357656
  index_anchor_offset_m: 10.34
---

# 83002172 — Hollywood Theatre

4122 NE Sandy Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `488a6843-6957-4814-815d-7a034edf161c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002172.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Churrigueresque ornament reduced to arches/cornices/finials; vertical sign not modeled

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002172 Hollywood Theatre (Portland) — manual review**

Sources: nomination Text + Photos cached sequentially in `conflation/oregon/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/83002172.py`, footprint-rooted via `_oregon_builder.py` + `_oregon_helpers.py`. No generic generator, no photo textures.
Packet: `models/oregon/by-gers/488a6843-6957-4814-815d-7a034edf161c/` (metadata.json + model.gltf, 928 tris, 139862 bytes).
Status: **publishable**

View compared: N diagonal pavilion vs 1926 north photo.

### Iteration 1 -> 2
Render1 rear azimuth + fan roof; iter2 north azimuth + inset auditorium roof, pavilion/marquee/commercial bays front. Ornament reduced.
Renders: render1, render2 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).

### Evidence / gaps
- Text: rhomboid stucco theatre, diagonal terra-cotta pavilion 3 levels, semicircular window, arched recesses, balcony/finials, 5-bay commercial section, clay tile roofs, blank auditorium mass
- Photo viewed: 1926 N elevation ornate pavilion+marquee, shops, blank E auditorium wall
- Gap: Churrigueresque ornament reduced to arches/cornices/finials; vertical sign not modeled
- Footprint: None

### Independent review — iteration 3
Reviewer did not sculpt this model. Read cached nomination text in `conflation/oregon/cache/`, viewed photo pages (pdftoppm) and render2, fixed largest discrepancies in `pipeline/manual/83002172.py`, reran with argument `3`.
Status: **publishable**
Packet after iter3: `models/oregon/by-gers/488a6843-6957-4814-815d-7a034edf161c/` (973 tris, 146356 bytes, metadata iterations=3).
Fixes: Footprint flat roof replacing red slab triangle over auditorium; clay-tile edge slimmed; entrance pavilion widened with stepped central pediment, deeper marquee + sign band (1926 north elevation photo).
Remaining: Churrigueresque ornament reduced to arches/cornices/finials/pediment; vertical sign not modeled; flat-roof/back-wall painter artifact in render3 is render-only.
Renders: render1, render2, render3 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).
