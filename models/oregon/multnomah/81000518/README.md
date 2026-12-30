---
nrhp_ref: '81000518'
nrhp_refs_all:
- '81000518'
name: Maegly, A. H., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 226 SW Kingston St.
gers_id: 9fa3bbe0-305d-4fbc-9a8b-6b40b0928d20
status: finished
publishable: true
held_reason: null
lon: -122.70628985882352
lat: 45.52210106470588
eave_height_m: 6.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000518.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000518.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000518
  review: pipeline/manual-review/81000518-REVIEW.md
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
source_script: pipeline/manual/81000518.py
model_file: models/oregon/multnomah/models-by-gers/9fa3bbe0-305d-4fbc-9a8b-6b40b0928d20.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70628985882352
  lat: 45.52210106470588
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000110000005768d60833ad5ec009ac7713d7c24640e090fc7733ad5ec09e6b4e14d7c24640e090fc7733ad5ec0382adc97d8c2464086144db134ad5ec0cde9b298d8c2464086144db134ad5ec04a9b0535d7c24640f0db10e335ad5ec04a9b0535d7c24640859be7e335ad5ec0dc9bdf30d1c246407ff5b86f35ad5ec0dc9bdf30d1c246407ff5b86f35ad5ec0bf40b566d0c246402d173b2b33ad5ec095c10765d0c246402d173b2b33ad5ec0778eb74bd1c246401bac490133ad5ec0778eb74bd1c24640514cde0033ad5ec029a9b816d2c246408d672b8a32ad5ec095e9e115d2c24640f8a7548932ad5ec0f9043f60d4c24640ec27ad0933ad5ec0f9043f60d4c246405768d60833ad5ec009ac7713d7c24640
  bbox:
  - -122.7064142
  - 45.5219847
  - -122.7062095
  - 45.522235
  index_anchor_offset_m: 5.88
---

# 81000518 — Maegly, A. H., House

226 SW Kingston St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9fa3bbe0-305d-4fbc-9a8b-6b40b0928d20`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000518.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
