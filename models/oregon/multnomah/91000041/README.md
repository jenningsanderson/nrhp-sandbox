---
nrhp_ref: '91000041'
nrhp_refs_all:
- '91000041'
name: Biltmore Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2014 NW Glisan St.
gers_id: 7f4d2f47-8168-452f-8b69-217d53559846
status: finished
publishable: true
held_reason: null
lon: -122.69280207619047
lat: 45.52614069047619
eave_height_m: 16.8
total_height_m: 16.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000041.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000041.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000041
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
source_script: pipeline/manual/91000041.py
model_file: models/oregon/multnomah/models-by-gers/7f4d2f47-8168-452f-8b69-217d53559846.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69280207619047
  lat: 45.52614069047619
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000015000000c1cb67d457ac5ec00669215c5cc34640c0ed09125bac5ec042f79b3f5cc34640966e5c105bac5ec04ea555e35bc34640cbf7e7fd5aac5ec0a97290c657c34640cce0deeb5aac5ec09a2db4ce53c3464067f0f78b59ac5ec0bda772da53c346405bcf108e59ac5ec0f3e8465854c3464016f0d70954ac5ec0ab50ee8854c3464064d23a0554ac5ec05e15037f53c34640c46d7e0d52ac5ec0ff0cca8f53c3464023a4c92052ac5ec0b5aa80d657c34640ac59c23552ac5ec00c9c22765cc34640e0ede64e55ac5ec0dde9735a5cc34640b152414555ac5ec09643e6255ac346406930b20955ac5ec0c0c293275ac34640ecb2a90455ac5ec0fc0e8f0e59c346406913718456ac5ec0af15230159c34640afd3a30458ac5ec0611cb7f358c3464062f1400958ac5ec09c1ac3f759c34640fd70ebc957ac5ec0c69970f959c34640c1cb67d457ac5ec00669215c5cc34640
  bbox:
  - -122.6930585
  - 45.5259856
  - -122.6925081
  - 45.5262592
  index_anchor_offset_m: 1.55
---

# 91000041 — Biltmore Apartments

2014 NW Glisan St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7f4d2f47-8168-452f-8b69-217d53559846`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000041.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Medallions/brackets simplified to belt/cornice bands; sash muntins not modelled; rear court simplified to south facade rhythm
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000041 Biltmore Apartments — REVIEW**

Status: **publishable**

Evidence: 1924 Mediterranean 5st U court, stucco belt courses, red tile cornice roof, vestibule entry.

Iteration (render1 -> render2, vs photos/text): Render1 fan roof filled court + edge bands; segmented roof/remapped. Render2 north court matches photo.

Gaps: Medallions simplified.

Script: `pipeline/manual/91000041.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
