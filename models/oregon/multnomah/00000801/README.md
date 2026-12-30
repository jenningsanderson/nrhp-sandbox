---
nrhp_ref: 00000801
nrhp_refs_all:
- 00000801
name: Oregon State Bank Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4200 NE Sandy Blvd.
gers_id: 49367861-e9e4-472c-944b-db85bd119aaf
status: finished
publishable: true
held_reason: null
lon: -122.61941626298926
lat: 45.53609152620379
eave_height_m: 8.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000801.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000801.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000801
  review: pipeline/manual-review/00000801-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 1635m2 merged adjoining vs 311m2 parcel
    independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer);
    NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/00000801.py
model_file: models/oregon/multnomah/models-by-gers/49367861-e9e4-472c-944b-db85bd119aaf.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.61932531
  lat: 45.5360891
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000a0000000812256b9ea75ec01b2d077aa8c44640ba601514aba75ec06232b0e99cc44640fc389a23aba75ec01dacff7398c446403bfc3559a3a75ec0e8c64f3e98c44640be7e2d54a3a75ec04cce3fb099c44640e95f3711a2a75ec07c52dca799c44640ef642607a2a75ec0a862748a9fc44640b3a899ffa1a75ec090d8ee1ea0c446402670eb6e9ea75ec03dda931ba0c446400812256b9ea75ec01b2d077aa8c44640
  bbox:
  - -122.6198205
  - 45.5358961
  - -122.6190441
  - 45.5363915
  index_anchor_offset_m: 7.1
---

# 00000801 — Oregon State Bank Building

4200 NE Sandy Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `49367861-e9e4-472c-944b-db85bd119aaf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000801.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- SW wedge lobe delineated by nomination facade dims in merged triangle
- Diagonal arched openings approximated

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 1635m2 merged adjoining vs 311m2 parcel independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review
