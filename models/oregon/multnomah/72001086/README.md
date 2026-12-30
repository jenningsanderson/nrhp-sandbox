---
nrhp_ref: '72001086'
nrhp_refs_all:
- '72001086'
name: Calvary Presbyterian Church
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1422 SW 11th Ave.
gers_id: f416516a-9645-4ab7-9176-f05d8852b289
status: finished
publishable: true
held_reason: null
lon: -122.6856087
lat: 45.5151431
eave_height_m: 6.3
total_height_m: 24.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001086
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/72001086.py
model_file: models/oregon/multnomah/models-by-gers/f416516a-9645-4ab7-9176-f05d8852b289.gltf
index: models/oregon/multnomah/index.yaml
---

# 72001086 — Calvary Presbyterian Church

1422 SW 11th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f416516a-9645-4ab7-9176-f05d8852b289`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/72001086.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture heightM 19.2 below photo spire proportion; spire to 23.5 estimated from photos (labelled), eave/ridge estimated
- Tracery/board-and-batten simplified; porte-cochere (removed, to be replaced per text) omitted

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**72001086 Calvary Presbyterian Church — REVIEW**

Status: **publishable**
Evidence: Cache Text+Photos read/viewed. 1882-83 High Victorian Gothic wood, white board-and-batten, steep dark roofs, SW louvered belfry+spire+pinnacles, buttresses, pointed windows, transept gable.
Iteration: Render1 transept/main roofs too wide, black buttress caps; narrowed roofs, trim caps. Render2 vs W/SW photos: white church, dark spire dominant.
Gaps: Spire height estimated from photo proportion (Overture 19.2 labelled disagreement); tracery simplified; removed porte-cochere omitted.
Script: `pipeline/manual/72001086.py` · Renders: render1/render2

### Independent review (2026-12-27, reviewer did not sculpt)
Verdict: **publishable**
Evidence: cache Text read, Photos viewed, render2/script/REVIEW/metadata inspected; render3 viewed after fix.
Largest discrepancy: Transept gables blank and belfry louvers rectangular/invisible on render faces; photos: tall pointed transept window, pointed louvered belfry openings, pinnacled spire SW.
Fix (iteration 3): Added tall pointed-arch windows on both transept gable ends and pointed belfry louvers on all 4 tower faces. Render3 viewed: louvers visible under spire, pointed transept window present. Footprint ~75x112ft text OK; spire height estimate labelled stands.
Renders: render1/render2/render3 · Metadata iterations=3, independentReview recorded.
