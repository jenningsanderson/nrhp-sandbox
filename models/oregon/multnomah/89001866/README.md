---
nrhp_ref: '89001866'
nrhp_refs_all:
- '89001866'
name: Menefee, L. B., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1634 SW. Myrtle St.
gers_id: 70b5e91c-952a-498b-9cef-e6e215a2ebc9
status: finished
publishable: true
held_reason: null
lon: -122.69481864
lat: 45.51020426
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001866.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001866.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001866
  review: pipeline/manual-review/89001866-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89001866.py
model_file: models/oregon/multnomah/models-by-gers/70b5e91c-952a-498b-9cef-e6e215a2ebc9.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69481864
  lat: 45.51020426
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f0000006354635378ac5ec078abf8d04fc14640f7dc53837aac5ec0771b8af150c146409187742e7bac5ec00886bd9a4dc14640d92269377aac5ec01406651a4dc14640eb3136197aac5ec073c6e6994dc14640bc3d080179ac5ec062d1be034dc1464027ac432479ac5ec062612de34bc146406a3414d275ac5ec0aba399dd49c14640415cdec174ac5ec0023917354ec14640651bb80375ac5ec019a9f7544ec14640b8bdeebe74ac5ec090357e3c4fc1464052efa99c76ac5ec0e97a473250c146407c9c69c276ac5ec0d7851f9c4fc1464099afdc1c78ac5ec08fa50f5d50c146406354635378ac5ec078abf8d04fc14640
  bbox:
  - -122.6950184
  - 45.5100667
  - -122.6946256
  - 45.5102827
  index_anchor_offset_m: 4.5
---

# 89001866 — Menefee, L. B., House

1634 SW. Myrtle St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `70b5e91c-952a-498b-9cef-e6e215a2ebc9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001866.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
