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
