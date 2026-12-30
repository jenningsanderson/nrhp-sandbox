---
nrhp_ref: '90001204'
nrhp_refs_all:
- '90001204'
name: Taylor, Ray E., House
state: montana
county: Flathead
county_slug: flathead
city: Whitefish
address: 900 S. Baker Ave.
gers_id: 5c31398a-7451-4915-a3b5-13d1d0d79e2b
status: finished
publishable: true
held_reason: null
lon: -114.33914996000001
lat: 48.40272014
eave_height_m: 5.7
total_height_m: 10.52
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001204.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001204.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001204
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
source_script: pipeline/manual/90001204.py
model_file: models/montana/flathead/models-by-gers/5c31398a-7451-4915-a3b5-13d1d0d79e2b.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.33914996000001
  lat: 48.40272014
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000c865378eb3955cc01da386808d33484079043752b6955cc00533a6608d334840af8dc23fb6955cc0841843948a334840fdeec27bb3955cc03048fab48a334840c865378eb3955cc01da386808d334840
  bbox:
  - -114.339253
  - 48.4026666
  - -114.3390798
  - 48.4027558
  index_anchor_offset_m: 12.91
---

# 90001204 — Taylor, Ray E., House

900 S. Baker Ave., Whitefish, Flathead County, Montana.

Status **finished**. GERS `5c31398a-7451-4915-a3b5-13d1d0d79e2b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001204.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001204 Taylor, Ray E., House (The Castle) — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/90001204.py`, footprint-rooted via `_batch2_builder.py`. No generic generator.

View compared: SE turret + chimney tower vs east/south photos.

### Iteration 1 -> 2
Render1 turret hidden behind tower and garage doors bowtied; re-aimed az45 (turret front, tower behind), garage doors as solid panels. Cross gables, stone skirting, crenellations, dormers retained.

Renders: render1, render2 (painter-sort artifacts on some openings are render-only; glTF is double-sided).

### Remaining gaps / flags
Arched wing wall/end parapets simplified.

### Independent review 2026-12-24 — FIXED
Independent review read Text cache, viewed east/south/north photos + render2. Fixed render3: planar cross gables, SE turret + chimney tower pulled inside footprint (protruded ~1.15m east), garage doors moved west->south face per south-exposure photo + parapet crenellation, east arched wing wall, crenelated end parapets, panel openings. Remaining: dormer crenellation simplified.
Render: render3 viewed and iterated (azimuth/painter-sort checks; glTF double-sided).
