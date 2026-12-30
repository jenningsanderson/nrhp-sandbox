---
nrhp_ref: '100005014'
nrhp_refs_all:
- '100005014'
name: Supreme Court and Library Building
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1163 State St.
gers_id: 2a0b881b-c155-44a6-83be-ef61559e1e0f
status: finished
publishable: true
held_reason: null
lon: -123.02764801666666
lat: 44.93752061666667
eave_height_m: 13.85
total_height_m: 15.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005014
  review: pipeline/manual-review/100005014-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable (substitute-labelled)** (held preserved: false).
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100005014.py
model_file: models/oregon/marion/models-by-gers/2a0b881b-c155-44a6-83be-ef61559e1e0f.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.02764801666666
  lat: 44.93752061666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000005c0eaac3c0c15ec093e1783e037846405ede7767c8c15ec0f6f69d1507784640b077da75cac15ec0ad6301b8fe774640ee597cafc6c15ec08b9356d7fc7746403746fcd4c2c15ec0d908c4ebfa7746405c0eaac3c0c15ec093e1783e03784640
  bbox:
  - -123.0279822
  - 44.937345
  - -123.0273904
  - 44.9377162
  index_anchor_offset_m: 3.2
---

# 100005014 — Supreme Court and Library Building

1163 State St., Salem, Marion County, Oregon.

Status **finished**. GERS `2a0b881b-c155-44a6-83be-ef61559e1e0f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005014.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Nomination not digitized in cache (.bad); substitute only
- Eagle/inscription ornament simplified; painter-sort mixes far facade in oblique render

## Judge / review summary

Review verdicts: Verdict: **publishable (substitute-labelled)** (held preserved: false). independentReview: recorded (separate agent)
