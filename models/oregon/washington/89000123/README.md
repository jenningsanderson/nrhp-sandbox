---
nrhp_ref: '89000123'
nrhp_refs_all:
- '89000123'
name: Blanton, M. E., House
state: oregon
county: Washington
county_slug: washington
city: Aloha
address: 3980 SW 170th Ave.
gers_id: f14e7478-e4c6-4891-ae54-8aaae54dad89
status: finished
publishable: true
held_reason: null
lon: -122.85151137272727
lat: 45.490989727272726
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000123
  review: pipeline/manual-review/89000123-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000123.py
model_file: models/oregon/washington/models-by-gers/f14e7478-e4c6-4891-ae54-8aaae54dad89.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.85151137272727
  lat: 45.490989727272726
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000000c0742b280b65ec0b537537cd7be4640f43a3d4a80b65ec0ebc0de69d7be46409b37f35080b65ec02d26361fd7be464085a570f37cb65ec05df28986d6be46407f2d54a37cb65ec08bf4ec03dabe46401f0b76687db65ec0f6622827dabe4640ef86d9707db65ec00211e2cad9be4640ca4862ee7fb65ec07e18213cdabe4640dc8541f47fb65ec0fc3905f9d9be4640c4e4b27680b65ec0432e8210dabe46400c0742b280b65ec0b537537cd7be4640
  bbox:
  - -122.851605
  - 45.4909218
  - -122.8513573
  - 45.491035
  index_anchor_offset_m: 2.35
---

# 89000123 — Blanton, M. E., House

3980 SW 170th Ave., Aloha, Washington County, Oregon.

Status **finished**. GERS `f14e7478-e4c6-4891-ae54-8aaae54dad89`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000123.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
