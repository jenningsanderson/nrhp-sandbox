---
nrhp_ref: '92001318'
nrhp_refs_all:
- '92001318'
name: Coquille City Hall
state: oregon
county: Coos
county_slug: coos
city: Coquille
address: 99 E. Second St.
gers_id: ef12cdef-6ffb-4541-a152-d506d81f684d
status: finished
publishable: true
held_reason: null
lon: -124.18824583333333
lat: 43.175740166666664
eave_height_m: 9.4
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001318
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
source_script: pipeline/manual/92001318.py
model_file: models/oregon/coos/models-by-gers/ef12cdef-6ffb-4541-a152-d506d81f684d.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.18824583333333
  lat: 43.175740166666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000002a2c02ad0a0c5fc059767753809645403f1471df0f0c5fc04134a95780964540c8c969f40f0c5fc0bbbe6ac07b964540a2d5c9190a0c5fc08507cdae7b964540969dd9090a0c5fc0ad60657e7f9645402a2c02ad0a0c5fc05976775380964540
  bbox:
  - -124.1884738
  - 43.1756495
  - -124.1881127
  - 43.1757917
  index_anchor_offset_m: 5.19
---

# 92001318 — Coquille City Hall

99 E. Second St., Coquille, Coos County, Oregon.

Status **finished**. GERS `ef12cdef-6ffb-4541-a152-d506d81f684d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001318.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- City Hall lettering omitted
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001318 Coquille City Hall — REVIEW**

Status: **publishable**

Evidence: Text+photos brick east1/west2 NE entry cornice quoins.

Iteration (render1 -> render2, vs photos/text): Render1 matched massing; retained render2.

Gaps: Lettering omitted.

Script: `pipeline/manual/92001318.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
