---
nrhp_ref: '78001691'
nrhp_refs_all:
- '78001691'
name: Bass Mansion
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 216 N. College St.
gers_id: 3170c2e2-7b01-4687-bfe8-399b27f889bf
status: finished
publishable: true
held_reason: null
lon: -114.08969784666667
lat: 46.51207779333333
eave_height_m: 7.55
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001691.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001691.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001691
  review: pipeline/manual-review/78001691-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 332m2 complex polygon vs no documented dims; main+portico composed inside
    envelope, footprint may include porch/grounds features - not clearly wrong given mansion scale/address
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78001691.py
model_file: models/montana/ravalli/models-by-gers/3170c2e2-7b01-4687-bfe8-399b27f889bf.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08969784666667
  lat: 46.51207779333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000f000000a0f8d62cbc855cc0ff13121f8e414740513bb2a8be855cc0db7faec78e414740da07b4cfbe855cc06aca04b28d414740802fe0c0bf855cc09aaac5f18d414740501e7123c0855cc03c0a21318b4147409ebe5422bf855cc08fac57ec8a4147403fcd2445bf855cc0b9e985f189414740e0f835edbd855cc05a571696894147405d763ef2bd855cc05a2904728941474052e5c5d3bc855cc007cf84268941474005ec59c6bc855cc025a07884894147406556ef70bb855cc05bcddf2989414740dcffb6ddba855cc0ac014a438d414740d5af743ebc855cc0c9d23da18d414740a0f8d62cbc855cc0ff13121f8e414740
  bbox:
  - -114.0898522
  - 46.511998
  - -114.0895304
  - 46.5121698
  index_anchor_offset_m: 21.9
---

# 78001691 — Bass Mansion

216 N. College St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `3170c2e2-7b01-4687-bfe8-399b27f889bf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78001691.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 332m2 complex polygon vs no documented dims; main+portico composed inside envelope, footprint may include porch/grounds features - not clearly wrong given mansion scale/address

## Judge / review summary

independentReview: recorded (separate agent)
