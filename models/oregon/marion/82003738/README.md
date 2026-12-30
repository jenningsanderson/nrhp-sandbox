---
nrhp_ref: '82003738'
nrhp_refs_all:
- '82003738'
name: Oregon State Forester's Office Building
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 2600 State St.
gers_id: 338a4357-e3d1-4cca-8768-27762f53a93f
status: finished
publishable: true
held_reason: null
lon: -123.00776384999999
lat: 44.93101927857143
eave_height_m: 4.3
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003738.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003738.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003738
  review: pipeline/manual-review/82003738-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82003738.py
model_file: models/oregon/marion/models-by-gers/338a4357-e3d1-4cca-8768-27762f53a93f.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.00776384999999
  lat: 44.93101927857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000e000000cb06e3f17ec05ec0ddff11972d77464035cb0aea80c05ec06b6c0abf2f7746405ed1521e82c05ec07e9bb45f2d7746405f926f5b80c05ec01f0f7d772b774640b7d100de82c05ec02882380f27774640ee1ba90881c05ec02f03290c257746401fc3bef87dc05ec04447bc862a774640cc9651d17dc05ec032dcca5c2a77464031d527147dc05ec0c03456ac2b774640ccc7ff2e7dc05ec06d640dcd2b774640f60192fa7cc05ec03132b7312c7746401f08da2e7ec05ec0ef0edf782d7746406c4661727ec05ec084447f0d2d774640cb06e3f17ec05ec0ddff11972d774640
  bbox:
  - -123.0079875
  - 44.9308181
  - -123.0076281
  - 44.9311446
  index_anchor_offset_m: 4.25
---

# 82003738 — Oregon State Forester's Office Building

2600 State St., Salem, Marion County, Oregon.

Status **finished**. GERS `338a4357-e3d1-4cca-8768-27762f53a93f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003738.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
