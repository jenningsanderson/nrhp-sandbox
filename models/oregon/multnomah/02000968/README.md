---
nrhp_ref: 02000968
nrhp_refs_all:
- 02000968
name: Irvington Bowman Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1825 and 1835 NE 16th Ave.
gers_id: be9a03a9-0d02-4c7d-b4a5-c8c28a6abbd3
status: finished
publishable: true
held_reason: null
lon: -122.64965387777778
lat: 45.53626951111111
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000968.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000968.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000968
  review: pipeline/manual-review/02000968-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/02000968.py
model_file: models/oregon/multnomah/models-by-gers/be9a03a9-0d02-4c7d-b4a5-c8c28a6abbd3.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64965387777778
  lat: 45.53626951111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000097c62fbc92a95ec05cee8277a8c4464090ccd9f195a95ec09eaffe74a8c44640d18d55ef95a95ec0616ef7729fc44640e5a892b792a95ec020ad7b759fc4464044c8d4b892a95ec017de9b95a3c4464060efb4eb94a95ec0ee5eee93a3c446402b4f20ec94a95ec0ed725b6ca4c4464038a7edba92a95ec017f2086ea4c4464097c62fbc92a95ec05cee8277a8c44640
  bbox:
  - -122.6497769
  - 45.536116
  - -122.6495799
  - 45.5363912
  index_anchor_offset_m: 7.32
---

# 02000968 — Irvington Bowman Apartments

1825 and 1835 NE 16th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `be9a03a9-0d02-4c7d-b4a5-c8c28a6abbd3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000968.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
