---
nrhp_ref: '04000614'
nrhp_refs_all:
- '04000614'
name: Medford Plaza Apartments
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 235 S. Oakdale Ave.
gers_id: b5e6b4f7-5fea-4962-8403-c787c0232706
status: finished
publishable: true
held_reason: null
lon: -122.87529107727273
lat: 42.321585977272726
eave_height_m: 19.6
total_height_m: 20.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000614.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000614.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000614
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
source_script: pipeline/manual/04000614.py
model_file: models/oregon/jackson/models-by-gers/b5e6b4f7-5fea-4962-8403-c787c0232706.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87529107727273
  lat: 42.321585977272726
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001600000087eb072b04b85ec07854466d2c29454086ff740305b85ec0543074362e29454038d2be5e06b85ec0bfa4e7cc2c294540f6df940307b85ec0e3384b242c294540f78370bb06b85ec0c00644882b2945406e72535e06b85ec0a3ab19be2a2945404aca822e06b85ec08bdf14562a2945406e72535e06b85ec03eb896242a294540850daa6807b85ec0cd02ed0e29294540a312e85d06b85ec01c1c36db26294540d32357fb05b85ec0ed832c0b26294540b008597105b85ec0577c9e9a26294540757d7ac704b85ec09923754c27294540b6f9da8e04b85ec00adf56d526294540d4884ff003b85ec01146a28625294540350d8ae601b85ec0ce3637a6272945405e166e5402b85ec0d982948e2829454005583f9102b85ec0cd02ed0e292945403421f7be02b85ec0a912656f29294540359a5c8c01b85ec02c3300af2a29454028452bf702b85ec08f34b8ad2d29454087eb072b04b85ec07854466d2c294540
  bbox:
  - -122.8754522
  - 42.3214577
  - -122.8750945
  - 42.3217228
  index_anchor_offset_m: 1.09
---

# 04000614 — Medford Plaza Apartments

235 S. Oakdale Ave., Medford, Jackson County, Oregon.

Status **finished**. GERS `b5e6b4f7-5fea-4962-8403-c787c0232706`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04000614.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**04000614 — Medford Plaza Apartments, Medford**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos International 7st concrete cross horizontal bands lobby brick canopy steel sash Overture height contradicted
Model: eave 19.6m total 20.6m roof flat, rooted in Overture footprint/GERS b5e6b4f7-5fea-4962-8403-c787c0232706, features bands,canopy,brickentry.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/04000614.py; models/oregon/by-gers/b5e6b4f7-5fea-4962-8403-c787c0232706/model.gltf + metadata.json; renders render1, render2, render3
