---
nrhp_ref: '86002782'
nrhp_refs_all:
- '86002782'
name: Rinard House
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 210 Jefferson St.
gers_id: 19b00e6d-9ced-42b6-881a-22a69e56d85d
status: finished
publishable: true
held_reason: null
lon: -115.34847978
lat: 47.59714446
eave_height_m: 3.1
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002782.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002782.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002782
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 11x5.5m rectangle fits log clubhouse; porch extends beyond footprint south
    as documented
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002782.py
model_file: models/montana/sanders/models-by-gers/19b00e6d-9ced-42b6-881a-22a69e56d85d.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.34847978
  lat: 47.59714446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000000dcd2b8d4ed65cc00f5e60fb6ecc47403e71a5434cd65cc074571b086ecc4740157fcae74bd65cc0f1ceeb996fcc4740197be5304ed65cc08bd5308d70cc47400dcd2b8d4ed65cc00f5e60fb6ecc4740
  bbox:
  - -115.3485444
  - 47.5971079
  - -115.3483829
  - 47.5971848
  index_anchor_offset_m: 24.86
---

# 86002782 — Rinard House

210 Jefferson St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `19b00e6d-9ced-42b6-881a-22a69e56d85d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002782.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 11x5.5m rectangle fits log clubhouse; porch extends beyond footprint south as documented

## Gaps

- Log chinking/pole railing simplified; palette from B&W

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002782 Rinard House — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially (2s pauses) into `conflation/batch2/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/86002782.py`, footprint-rooted via `_batch2_builder.py`. No generic generator, no photo textures. Palette inferred from B&W photos + text materials (labeled in metadata).

View compared: south log facade/porch vs photo looking north.

### Iteration 1 -> 2
Render1 showed rear elevation; flipped azimuth so south paired windows, end doors, pole porch face camera.
Renders: render1, render2 (painter-sort artifacts on some roof/opening planes are render-only; glTF is double-sided).

### Evidence
- Text: 1-story log-and-mortar on stone foundation, south full-width pole porch, 3 paired 1/1 windows + flanking doors, shingled gable ends, north frame addition, brick chimney, wood-shingle gable
- Photo looking north: long low log facade, shallow gable roof, paired windows, end doors, porch shadow line

### Remaining gaps / flags
- Log chinking/pole railing simplified; palette from B&W
- Footprint: Footprint 11x5.5m rectangle fits log clubhouse; porch extends beyond footprint south as documented

### Independent review (render3, 2026-12-27) — publishable
Reviewer did not sculpt. Re-read cached nomination text, viewed nomination photos vs render2, fixed largest discrepancies, reran script arg 3 and viewed render3 (render3). South facade corrected from 3 single windows to 3 paired windows (6) flanked by doors per text/photo; porch poles thickened with pole railing and two step sets; north addition now 2 boarded doors + 1 window. Footprint fits log clubhouse; publishable.
