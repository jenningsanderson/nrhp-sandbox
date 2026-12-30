---
nrhp_ref: '98001084'
nrhp_refs_all:
- '98001084'
name: Union League of America Hall
state: montana
county: Meagher
county_slug: meagher
city: White Sulphur Springs
address: Crawford St. at Central Ave. S
gers_id: 30f02362-9f2f-4495-b651-2d3c8e083b8d
status: finished
publishable: true
held_reason: null
lon: -110.90294666999995
lat: 46.54485374700005
eave_height_m: 4.55
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001084
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/98001084.py
model_file: models/montana/meagher/models-by-gers/30f02362-9f2f-4495-b651-2d3c8e083b8d.gltf
index: models/montana/meagher/index.yaml
---

# 98001084 — Union League of America Hall

Crawford St. at Central Ave. S, White Sulphur Springs, Meagher County, Montana.

Status **finished**. GERS `30f02362-9f2f-4495-b651-2d3c8e083b8d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001084.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98001084 Union League of America Hall — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/98001084.py`, footprint-rooted via `_batch2_builder.py`. No generic generator.

View compared: North front + west chimney vs 1997 photos.

### Iteration 1 -> 2
Render1 already close; added narrow corner boards per text. Raised basement, paired-door front with landing/steps/railings, 4-window sides, blank south, 2 ridge + tall west chimneys.

Renders: render1, render2 (painter-sort artifacts on some openings are render-only; glTF is double-sided).

### Remaining gaps / flags
Pedimented heads simplified; footprint width 1.7m over text.

### Independent review 2026-12-24 — FIXED
Independent review read Text cache, viewed 1997 photos + render2. Fixed render3: planar gable, paired north doors + sign board (was single door + invented gable window), east elevation two south doors + 3 windows (was 1 door), six steps, basement windows, narrower west chimney, panel openings. Remaining: pedimented heads simplified, footprint width 1.7m over text.
Render: render3 viewed and iterated (azimuth/painter-sort checks; glTF double-sided).
