---
nrhp_ref: '98001338'
nrhp_refs_all:
- '98001338'
name: Scherlie, Anna, Homestead Shack
state: montana
county: Blaine
county_slug: blaine
city: Turner
address: MT 241, S. of the Canadian border
gers_id: bc78a238-abf5-44d0-9988-7381b303d4cd
status: finished
publishable: true
held_reason: null
lon: -108.39099182
lat: 48.850279
eave_height_m: 2.75
total_height_m: 4.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001338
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
source_script: pipeline/manual/98001338.py
model_file: models/montana/blaine/models-by-gers/bc78a238-abf5-44d0-9988-7381b303d4cd.gltf
index: models/montana/blaine/index.yaml
anchor:
  lon: -108.39099182
  lat: 48.850279
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000002d9d6a8805195bc0aa471adcd66c4840cd04c3b906195bc0aa471adcd66c4840cd04c3b906195bc0b16ce690d46c48402d9d6a8805195bc0b16ce690d46c48402d9d6a8805195bc0aa471adcd66c4840
  bbox:
  - -108.3910355
  - 48.850237
  - -108.3909627
  - 48.850307
  index_anchor_offset_m: 10.77
---

# 98001338 — Scherlie, Anna, Homestead Shack

MT 241, S. of the Canadian border, Turner, Blaine County, Montana.

Status **finished**. GERS `bc78a238-abf5-44d0-9988-7381b303d4cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001338.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98001338 Anna Scherlie Homestead Shack — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/98001338.py`, footprint-rooted via `_batch2_builder.py`. No generic generator.

View compared: Gable end + lean-to vs house looking west/north.

### Iteration 1 -> 2
Render1 roof read hip-like and vestibule hidden; steepened gable (ridge 4.55m), re-aimed az50 so SE vestibule + south slope + north lean-to read. Metal roof, clapboard, imitation-brick gables, stone foundation.

Renders: render1, render2 (painter-sort artifacts on some openings are render-only; glTF is double-sided).

### Remaining gaps / flags
Complex: outhouse/storage/well not modeled. Colors inferred from B&W.

### Independent review 2026-12-24 — FIXED
Independent review read Text cache, viewed photos (outhouse/well/house W+N/storage) + render2. Fixed render3: planar gable roof (was hip-like fan), panel openings, east gable window, corner boards, lean-to east door + 4-light window north of it. Remaining: complex outhouse/storage/well not modeled, colors inferred from B&W.
Render: render3 viewed and iterated (azimuth/painter-sort checks; glTF double-sided).
