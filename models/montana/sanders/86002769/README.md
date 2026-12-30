---
nrhp_ref: '86002769'
nrhp_refs_all:
- '86002769'
name: Ward Hotel
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 919 Main St.
gers_id: 63880a16-826b-4e3e-ab44-c531b4cc3785
status: finished
publishable: true
held_reason: null
lon: -115.34760898699994
lat: 47.59454416300008
eave_height_m: 7.4
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002769.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002769.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002769
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 600m2 trapezoid incl. east 1-story annex; indep review split main/annex
    along inferred line, outer walls follow polygon
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002769.py
model_file: models/montana/sanders/models-by-gers/63880a16-826b-4e3e-ab44-c531b4cc3785.gltf
index: models/montana/sanders/index.yaml
---

# 86002769 — Ward Hotel

919 Main St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `63880a16-826b-4e3e-ab44-c531b4cc3785`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002769.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 600m2 trapezoid incl. east 1-story annex; indep review split main/annex along inferred line, outer walls follow polygon

## Gaps

- East annex split from main block along inferred line in merged polygon; split position not documented
- Palette: brick inferred from text, B&W photo

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002769 Ward Hotel — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially (2s pauses) into `conflation/batch2/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/86002769.py`, footprint-rooted via `_batch2_builder.py`. No generic generator, no photo textures. Palette inferred from B&W photos + text materials (labeled in metadata).

View compared: north 8-bay brick facade vs photo looking west.

### Iteration 1 -> 2
Render1 flat-roof fan covered facade; replaced with parapet slab, flipped azimuth, hood/awning retained.
Renders: render1, render2 (painter-sort artifacts on some roof/opening planes are render-only; glTF is double-sided).

### Evidence
- Text: 2-story brick-veneer hotel, north 8+8 sash w/ stone relieving arches, centered doors w/ gabled bracketed hood, picture windows+awning entry, corbeled cornice N+W, west entrance, east 1-story annex
- Photo looking west: long 2-story brick facade, regular upper windows, storefront awnings, flat parapet roof

### Remaining gaps / flags
- East annex merged into footprint polygon, modeled at main height on east edge - annex step-down not separable from polygon
- Palette: brick inferred from text, B&W photo
- Footprint: Footprint 600m2 trapezoid incl. east annex; main block+annex not separable, walls follow polygon

### Independent review (render3, 2026-12-27) — publishable
Reviewer did not sculpt. Re-read cached nomination text, viewed nomination photos vs render2, fixed largest discrepancies, reran script arg 3 and viewed render3 (render3). Oversized rotated roof box replaced with polygon flat roofs. Merged polygon split into 2-story main block + east 1-story annex (text: east wall adjoins one-story annex) along an inferred, labelled split line - annex no longer reads full-height. Gabled bracketed entry hood; camera NNW showing north 8+8 facade and annex step-down. Publishable with split-position caveat.
