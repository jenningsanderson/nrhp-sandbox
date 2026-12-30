---
nrhp_ref: '75001594'
nrhp_refs_all:
- '75001594'
name: First Congregational Church
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1126 SW Park St.
gers_id: 77a416cc-1720-4d15-851d-d57cd5bf8329
status: finished
publishable: true
held_reason: null
lon: -122.6820266
lat: 45.5164097
eave_height_m: 11.8
total_height_m: 29.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001594.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001594.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001594
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Footprint bbox 38.1x37.4m rotated -21deg, area 846m2 vs text 94x98ft=855m2: good;
    towers at footprint corners'
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/75001594.py
model_file: models/oregon/multnomah/models-by-gers/77a416cc-1720-4d15-851d-d57cd5bf8329.gltf
index: models/oregon/multnomah/index.yaml
---

# 75001594 — First Congregational Church

1126 SW Park St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `77a416cc-1720-4d15-851d-d57cd5bf8329`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001594.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint bbox 38.1x37.4m rotated -21deg, area 846m2 vs text 94x98ft=855m2: good; towers at footprint corners

## Gaps

- Text says smaller NW/SE towers removed 1940 but nomination photos show domed turret; modelled as photographed, flagged
- Carved ornament/tracery simplified

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**75001594 First Congregational Church, Portland — manual review (Oregon tranche 1, sculpt 4/5)**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially to
`conflation/oregon/cache/75001594-Text.pdf` / `75001594-Photos.pdf`, text read
(pdftotext), photo pages rendered and viewed. Bespoke script
`pipeline/manual/75001594.py` via `_oregon_builder.py` + `_or4_helpers.py`,
rooted in Overture footprint/GERS `77a416cc-1720-4d15-851d-d57cd5bf8329`. No generic generator, no photo textures.

View compared: front elevation, tall tower right/domned turret left. Matched: basalt, Greek-cross roofs, tall domed tower, huge arched stained window, triple doors.

### Iteration 1 -> 2
cross-roof lowered, domes lightened to stone accent. Renders: render1, render2 (render2 viewed
against nomination photos; painter-sort diagonal shading on flat slabs is
render-only, glTF is double-sided).

### Remaining gaps / flags
smaller towers removed 1940 per text but domed turret in photos - modelled as photographed, flagged. Evidence, footprint mismatch and provenance in packet
`models/oregon/by-gers/77a416cc-1720-4d15-851d-d57cd5bf8329/metadata.json` (iterations=2).

### Independent review (render3) — publishable
Reviewer did not sculpt. Cache nomination Text read (pdftotext) + Photos pages rendered/viewed + render2 viewed. Largest: render2 azimuth hid front elevation; basalt near-black; huge arched window undersized, base arcade missing; domes 3-tier cauliflower. Fixed: AZ 125->180 (front window+doors between towers), stone/roof lightened, window 4.2->5.6m wide + 5 base arches, 6-tier domes. Render3 viewed vs front photo. Remaining: smaller-tower text/photo conflict flagged (modelled as photographed); ornament/tracery simplified; dome tiers still ringed.
Metadata iterations=3, renders render1-3.
