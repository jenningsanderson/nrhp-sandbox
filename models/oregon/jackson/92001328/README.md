---
nrhp_ref: '92001328'
nrhp_refs_all:
- '92001328'
name: Peerless Rooms Building
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 243--249 Fourth St.
gers_id: 0d765a37-76d8-4204-8106-0d8515d1e3b9
status: finished
publishable: true
held_reason: null
lon: -122.7077554
lat: 42.19756114
eave_height_m: 7.8
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001328
  review: pipeline/manual-review/92001328-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 207m2 rect 25.7x8m vs nomination 25x65ft=151m2;
    length oversize/merges rear addition, needs rematch | Verdict: held independentReviewNote: same-agent
    critical judge second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/92001328.py
model_file: models/oregon/jackson/models-by-gers/0d765a37-76d8-4204-8106-0d8515d1e3b9.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.7077554
  lat: 42.19756114
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000005000000f05af8b04dad5ec074e6c3584b194540eac836154ead5ec0bdcc0b0b491945404682042049ad5ec0ac3940304719454081b45abb48ad5ec06353f87d49194540f05af8b04dad5ec074e6c3584b194540
  bbox:
  - -122.7078908
  - 42.197485
  - -122.7075642
  - 42.1976119
  index_anchor_offset_m: 2.69
---

# 92001328 — Peerless Rooms Building

243--249 Fourth St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `0d765a37-76d8-4204-8106-0d8515d1e3b9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001328.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Length 25.8 vs 19.8m rear addition merged, assumptive lobe

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 207m2 rect 25.7x8m vs nomination 25x65ft=151m2; length oversize/merges rear addition, needs rematch | Verdict: held independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review
