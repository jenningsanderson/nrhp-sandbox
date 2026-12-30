---
nrhp_ref: '100003460'
nrhp_refs_all:
- '100003460'
name: Kiernan House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1020 SW Cheltenham Ct.
gers_id: 7b663147-c4b8-4354-85d1-782945e9125a
status: finished
publishable: true
held_reason: null
lon: -122.69143093333334
lat: 45.48164662
eave_height_m: 4.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003460.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003460.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003460
  review: pipeline/manual-review/100003460-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review
    pass; depth limit prevented child reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/100003460.py
model_file: models/oregon/multnomah/models-by-gers/7b663147-c4b8-4354-85d1-782945e9125a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69143093333334
  lat: 45.48164662
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000734a404c42ac5ec0d5a01e91a5bd46404fe78a5242ac5ec01191f52fa4bd4640579f61203eac5ec01163e30ba4bd464069c537143eac5ec0e048a0c1a6bd464069801cde3dac5ec0b7c9f2bfa6bd4640636424d63dac5ec05c1c959ba8bd4640f28e9d013fac5ec0ebd67ca6a8bd4640ce2be8073fac5ec033d13131a7bd4640cd3f55e03fac5ec06f8dbe38a7bd4640d9603cde3fac5ec0090acdbfa7bd46406d173f3242ac5ec092bfc5d4a7bd4640b4f4b23742ac5ec075da649ea6bd4640084f328342ac5ec03419e9a0a6bd4640ba6ccf8742ac5ec0ff1fcc92a5bd4640734a404c42ac5ec0d5a01e91a5bd4640
  bbox:
  - -122.6915607
  - 45.4815688
  - -122.6912742
  - 45.4817093
  index_anchor_offset_m: 1.75
---

# 100003460 — Kiernan House

1020 SW Cheltenham Ct., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7b663147-c4b8-4354-85d1-782945e9125a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100003460.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
