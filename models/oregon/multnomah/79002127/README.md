---
nrhp_ref: '79002127'
nrhp_refs_all:
- '79002127'
name: Bates-Seller House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2381 NW Flanders St.
gers_id: c262a19b-f664-4974-a5ab-d018739f022e
status: finished
publishable: true
held_reason: null
lon: -122.70018703333334
lat: 45.525727458333336
eave_height_m: 8.3
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002127.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002127.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002127
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/79002127.py
model_file: models/oregon/multnomah/models-by-gers/c262a19b-f664-4974-a5ab-d018739f022e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70018703333334
  lat: 45.525727458333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000c0000008a44fc1ed0ac5ec09874ef3c4cc34640e35e4f2ad0ac5ec01476f63a4ec34640297ba6f2d1ac5ec08bc0fd254ec34640dc6a31d3d1ac5ec0ab3308bd48c346408f43b3a1d1ac5ec06a728cbf48c34640a785819dd1ac5ec05e5441fb47c34640f02ce68ccdac5ec0ed3c3b2a48c3464067a5ff9bcdac5ec0c2f9d4b14ac346402b5ca0eecdac5ec06ffb79ae4ac346405bf745f8cdac5ec009e819564cc34640e3022be2cfac5ec056b3733f4cc346408a44fc1ed0ac5ec09874ef3c4cc34640
  bbox:
  - -122.7003142
  - 45.5256342
  - -122.7000458
  - 45.5258249
  index_anchor_offset_m: 1.47
---

# 79002127 — Bates-Seller House

2381 NW Flanders St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c262a19b-f664-4974-a5ab-d018739f022e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002127.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Verandah balustrade missing in 1979 photos (text) - omitted as photographed; column capitals simplified
- Footprint main depth includes verandah; walls inset to text 35ft depth
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002127 Bates-Seller House — REVIEW**

Status: **publishable**

Evidence: 1908 Colonial Revival 2.5st main 60x35ft + rear wing, south verandah/portico, dormers, 3 chimneys.

Iteration (render1 -> render2, vs photos/text): Render1 viewed rear (verandah hidden); AZ corrected to south front. Render2 matches 1979 south facade.

Gaps: Balustrade absent as photographed; capitals simplified.

Script: `pipeline/manual/79002127.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
