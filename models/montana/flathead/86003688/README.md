---
nrhp_ref: '86003688'
nrhp_refs_all:
- '86003688'
name: Heaven's Peak Fire Lookout
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Mount Cannon
gers_id: 583221d5-78f5-4024-9bf0-72e45c6f2c7a
status: finished
publishable: true
held_reason: null
lon: -114.0206444
lat: 48.518091000000005
eave_height_m: 3.48
total_height_m: 3.62
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003688.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003688.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003688
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86003688.py
model_file: models/montana/flathead/models-by-gers/583221d5-78f5-4024-9bf0-72e45c6f2c7a.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.0206444
  lat: 48.518091000000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000000e5efde51815cc0126a865451424840ca6fd1c952815cc0126a865451424840ca6fd1c952815cc08411fb045042484000e5efde51815cc08411fb045042484000e5efde51815cc0126a865451424840
  bbox:
  - -114.020678
  - 48.518067
  - -114.020622
  - 48.518107
  index_anchor_offset_m: 15.41
---

# 86003688 — Heaven's Peak Fire Lookout

Mount Cannon, West Glacier, Flathead County, Montana.

Status **finished**. GERS `583221d5-78f5-4024-9bf0-72e45c6f2c7a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003688.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86003688 Heaven's Peak Fire Lookout — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/86003688.py`, footprint-rooted via `_batch2_builder.py`. No generic generator.

View compared: Inset cab on stone parapet vs Photo 1.

### Iteration 1 -> 2
Render1 roof slab oversized/thick and base blank; shrank/thinned flat roof, darkened glass band, added stone coursing stripes. Stone parapet walkway, glazed cab, corner anchors, steps retained.

Renders: render1, render2 (painter-sort artifacts on some openings are render-only; glTF is double-sided).

### Remaining gaps / flags
Z-brace shutters simplified to mullions; step placement inferred.

### Independent review 2026-12-24 — FIXED
Independent review read Text cache, viewed Photos 1-2 + render2. Largest discrepancy: render2 full glass band contradicted Photo 1/text (Z-braced shutters closed over windows). Fixed render3: dark wood shuttered cab with railed shutter panels + small 4-light window, thinner flat roof, diagonal corner anchor cables, panel door at walkway level. Remaining: Z-brace diagonal simplified, steps placement inferred.
Render: render3 viewed and iterated (azimuth/painter-sort checks; glTF double-sided).
