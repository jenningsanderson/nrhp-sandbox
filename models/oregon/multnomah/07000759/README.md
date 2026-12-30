---
nrhp_ref: 07000759
nrhp_refs_all:
- 07000759
name: Yale Union Laundry Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 800 SE 10th Ave.
gers_id: 72a6eadd-ca28-417d-82be-ace75bffcb87
status: finished
publishable: true
held_reason: null
lon: -122.65539488571429
lat: 45.51684505714286
eave_height_m: 9.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000759.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000759.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000759
  review: pipeline/manual-review/07000759-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/07000759.py
model_file: models/oregon/multnomah/models-by-gers/72a6eadd-ca28-417d-82be-ace75bffcb87.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65539488571429
  lat: 45.51684505714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000090d4e70ff2a95ec0da26704628c246406c5a2904f2a95ec064f1513530c2464047eb0324f5a95ec0ca2c8c3e30c24640eefec23cf5a95ec0fc1bb4571fc24640151e34bbeea95ec031a53f451fc24640c724c8adeea95ec0e02b5f3c28c2464090d4e70ff2a95ec0da26704628c24640
  bbox:
  - -122.6555931
  - 45.5165793
  - -122.6551928
  - 45.5170973
  index_anchor_offset_m: 14.13
---

# 07000759 — Yale Union Laundry Building

800 SE 10th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `72a6eadd-ca28-417d-82be-ace75bffcb87`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000759.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
