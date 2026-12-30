---
nrhp_ref: 02000659
nrhp_refs_all:
- 02000659
name: Medford Grocery Company Warehouse
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 40 E. 10th St.
gers_id: 7cc2e617-539a-45e0-b1d2-00799ea9ef3b
status: finished
publishable: true
held_reason: null
lon: -122.8705006
lat: 42.32315627692307
eave_height_m: 8.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000659.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000659.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000659
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review
    pass; depth limit prevented child reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/02000659.py
model_file: models/oregon/jackson/models-by-gers/7cc2e617-539a-45e0-b1d2-00799ea9ef3b.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.8705006
  lat: 42.32315627692307
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000001d14de2fb0b75ec034d8d4795429454098f8a3a8b3b75ec0bfea6dd85b294540aa07718ab3b75ec0d75a4ef85b294540aaf06778b3b75ec0a1d1c20a5c294540f4a0455bbab75ec0c905c2a96a29454047b6a970bab75ec017d11b936a294540e865b911bbb75ec065e42cec692945401cfadd2abeb75ec00dbf40b566294540a1a822cbb8b75ec0a8f0564c5b294540d7039c94b8b75ec09c148b845b2945403fde509db3b75ec0b3d716f95029454057201f99b3b75ec04e9cdcef502945401d14de2fb0b75ec034d8d47954294540
  bbox:
  - -122.8709819
  - 42.3227825
  - -122.8701286
  - 42.3235676
  index_anchor_offset_m: 19.03
---

# 02000659 — Medford Grocery Company Warehouse

40 E. 10th St., Medford, Jackson County, Oregon.

Status **finished**. GERS `7cc2e617-539a-45e0-b1d2-00799ea9ef3b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000659.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000659 — Medford Grocery Company Warehouse, Medford**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos brick warehouse basement arch windows common bond sash recessed entry concrete additions
Model: eave 8.0m total 9.0m roof flat, rooted in Overture footprint/GERS 7cc2e617-539a-45e0-b1d2-00799ea9ef3b, features archbase,entry.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/02000659.py; models/oregon/by-gers/7cc2e617-539a-45e0-b1d2-00799ea9ef3b/model.gltf + metadata.json; renders render1, render2, render3
