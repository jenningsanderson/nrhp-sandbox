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
  review: pipeline/manual-review/86002769-REVIEW.md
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
