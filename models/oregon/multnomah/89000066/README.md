---
nrhp_ref: '89000066'
nrhp_refs_all:
- '89000066'
name: Bedell Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 520--538 SW 6th Ave.
gers_id: 07aeae70-40f7-4bcf-a46f-efe375fd8fd9
status: finished
publishable: true
held_reason: null
lon: -122.67784958
lat: 45.51989564
eave_height_m: 54.0
total_height_m: 54.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000066
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/89000066.py
model_file: models/oregon/multnomah/models-by-gers/07aeae70-40f7-4bcf-a46f-efe375fd8fd9.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67784958
  lat: 45.51989564
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000000f86956563ab5ec074c872b790c24640b47977bf65ab5ec0c69d770888c2464017c8a29f5fab5ec0e0bda3c684c2464071d4c0455dab5ec08ee89e758dc246400f86956563ab5ec074c872b790c24640
  bbox:
  - -122.6780852
  - 45.519677
  - -122.6775679
  - 45.5200414
  index_anchor_offset_m: 4.41
---

# 89000066 — Bedell Building

520--538 SW 6th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `07aeae70-40f7-4bcf-a46f-efe375fd8fd9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000066.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Awnings/signage in 1988 street photos omitted as later retail dressing; terra-cotta ornament simplified to bands/pilasters
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000066 Bedell Building — REVIEW**

Status: **publishable**

Evidence: 1925 12st terra cotta, W7/S8 bays over 5-bay base, pilasters/entablature/belt, corner towers.

Iteration (render1 -> render2, vs photos/text): Render1 west grid matched photo; retained, verified bay counts vs text for render2.

Gaps: Awnings omitted; ornament simplified.

Script: `pipeline/manual/89000066.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
