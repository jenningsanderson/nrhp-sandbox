---
nrhp_ref: '82003733'
nrhp_refs_all:
- '82003733'
name: McDonald Theater Building
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1004-1044 Willamette St.
gers_id: 7ba6ea0d-d115-4a24-95fb-861e22b59fe9
status: finished
publishable: true
held_reason: null
lon: -123.0931936
lat: 44.0485357
eave_height_m: 7.15
total_height_m: 8.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003733.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003733.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003733
  review: pipeline/manual-review/82003733-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'footprint 47.9x49.0m vs nomination 160x130ft (48.8x39.6m): front matches, depth
    ~8m oversize westward'
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable (footprint mismatch flagged, not held). | Verdict:
    **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82003733.py
model_file: models/oregon/lane/models-by-gers/7ba6ea0d-d115-4a24-95fb-861e22b59fe9.gltf
index: models/oregon/lane/index.yaml
---

# 82003733 — McDonald Theater Building

1004-1044 Willamette St., Eugene, Lane County, Oregon.

Status **finished**. GERS `7ba6ea0d-d115-4a24-95fb-861e22b59fe9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003733.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 47.9x49.0m vs nomination 160x130ft (48.8x39.6m): front matches, depth ~8m oversize westward

## Gaps

- Footprint depth 47.9m vs text 130ft/39.6m (front 49.0m matches 160ft): rooted as-is, mismatch flagged; west portion may include later/adjacent mass
- Sign lettering, lion-head and egg-dart detail simplified; marquee is 1938-type form, not 1925 copper original
- Render1 viewed: front foreshortened/roof-dominated at AZ125, awnings read as fins - AZ38 frontal, tile/awning softened for render2

## Judge / review summary

Review verdicts: Verdict: publishable (footprint mismatch flagged, not held). | Verdict: **publishable**. independentReview: recorded (separate agent)
