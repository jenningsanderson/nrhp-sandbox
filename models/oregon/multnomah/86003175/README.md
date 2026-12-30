---
nrhp_ref: '86003175'
nrhp_refs_all:
- '86003175'
name: Benson Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 309 S.W. Broadway
gers_id: 6b6bd3c3-57ed-4c65-b8dc-f9dc702b1f02
status: finished
publishable: true
held_reason: null
lon: -122.67870320405682
lat: 45.521776246217385
eave_height_m: 38.0
total_height_m: 47.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003175
  review: pipeline/manual-review/86003175-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent
    critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/86003175.py
model_file: models/oregon/multnomah/models-by-gers/6b6bd3c3-57ed-4c65-b8dc-f9dc702b1f02.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6787851625
  lat: 45.521743975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000008000000138255f572ab5ec044b2367cc1c246404a76114b6fab5ec0b06e6182bfc246402f2af3a06aab5ec01e77007ad0c246401a62067470ab5ec0ac25789ed3c2464025dc758071ab5ec084ccdfcecfc24640135443d172ab5ec086b07504cbc2464035ae241e75ab5ec03d1dd9a6c2c24640138255f572ab5ec044b2367cc1c24640
  bbox:
  - -122.6790233
  - 45.5214694
  - -122.6783831
  - 45.5220831
  index_anchor_offset_m: 7.32
---

# 86003175 — Benson Hotel

309 S.W. Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `6b6bd3c3-57ed-4c65-b8dc-f9dc702b1f02`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003175.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- 1913 north 100x100ft half only; 1959 southern addition in same polygon not modelled
- V light court simplified, mansard dormers simplified

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review
