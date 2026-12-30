---
nrhp_ref: '01000155'
nrhp_refs_all:
- '01000155'
name: Benson, Simon, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1803 SW Park Ave.
gers_id: 8df42a11-2cf9-42a4-9bbc-cab2a3f0b732
status: finished
publishable: true
held_reason: null
lon: -122.68537943999999
lat: 45.512301300000004
eave_height_m: 7.6
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000155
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
source_script: pipeline/manual/01000155.py
model_file: models/oregon/multnomah/models-by-gers/8df42a11-2cf9-42a4-9bbc-cab2a3f0b732.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68537943999999
  lat: 45.512301300000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000cb3967fadbab5ec0c02500ff94c1464023658ba4ddab5ec0b9347ee195c146407041b62cdfab5ec0d446753a90c1464018169282ddab5ec0da37f7578fc14640cb3967fadbab5ec0c02500ff94c14640
  bbox:
  - -122.6854965
  - 45.512187
  - -122.6853014
  - 45.5123865
  index_anchor_offset_m: 2.21
---

# 01000155 — Benson, Simon, House

1803 SW Park Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8df42a11-2cf9-42a4-9bbc-cab2a3f0b732`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000155.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint 20.4x8.5m strip includes porch; walls inset, porch modelled in strip. Grillwork rendered as rail bands, not individual arches
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**01000155 Simon Benson House — REVIEW**

Status: **publishable**

Evidence: c.1900 Queen Anne 2.5st, jerkin-head roof, wraparound porch grillwork, sleeping balcony, east bay.

Iteration (render1 -> render2, vs photos/text): Render1 viewed rear; AZ to street front. Render2 porch/balcony/bay visible as photos.

Gaps: Grillwork as rail bands.

Script: `pipeline/manual/01000155.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
