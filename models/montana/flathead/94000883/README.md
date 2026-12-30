---
nrhp_ref: '94000883'
nrhp_refs_all:
- '94000883'
name: Ferguson House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 320 Fourth Ave. W.
gers_id: b7fa7ad3-3b42-4562-8e54-15cd0a363b11
status: finished
publishable: true
held_reason: null
lon: -114.31538902222223
lat: 48.18760404444444
eave_height_m: 5.13
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000883.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000883.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000883
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000883.py
model_file: models/montana/flathead/models-by-gers/b7fa7ad3-3b42-4562-8e54-15cd0a363b11.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31538902222223
  lat: 48.18760404444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000090000006b8313d12f945cc0da177552041848406a38c02731945cc045ce67e503184840c383c19030945cc065f3829900184840b94038552d945cc088afc0a1011848409595cbeb2d945cc0aa4b21eb04184840656ab7022f945cc00af8359204184840a7e617ca2e945cc06f95cc5603184840acff73982f945cc016365e15031848406b8313d12f945cc0da17755204184840
  bbox:
  - -114.3155002
  - 48.1875183
  - -114.3152669
  - 48.1876501
  index_anchor_offset_m: 3.63
---

# 94000883 — Ferguson House

320 Fourth Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `b7fa7ad3-3b42-4562-8e54-15cd0a363b11`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000883.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- FOOTPRINT MISMATCH FLAGGED: provisional/low-confidence OSM polygon 15.05x11.40m rotated ~13deg is larger than cottage in photos; massing hand-zoned to photo proportions (~10m front, porch+main+rear wing depth) inside footprint frame, excess not filled. Match itself needs coordinator review.
- Eave 3.6m/ridge 6.3m by photo front-width ratio; Overture ML 5.13m lies between. Chimney top 7.19m.
- Rear shed (photo p.9, separate contributing resource) excluded - not in this GERS model.
- Shinglework represented by banding strips, turned posts by cylinders+capitals; side-window assignment north=p.3/south=p.7 is inference.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
