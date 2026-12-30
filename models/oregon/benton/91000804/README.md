---
nrhp_ref: '91000804'
nrhp_refs_all:
- '91000804'
name: Lewisburg Hall and Warehouse Company Building
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 6000 NE. Elliott Cir.
gers_id: 3f814b43-1afb-4fa8-bd59-7b9730c7d00e
status: finished
publishable: true
held_reason: null
lon: -123.2404059
lat: 44.6316126
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000804.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000804.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000804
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
source_script: pipeline/manual/91000804.py
model_file: models/oregon/benton/models-by-gers/3f814b43-1afb-4fa8-bd59-7b9730c7d00e.gltf
index: models/oregon/benton/index.yaml
---

# 91000804 — Lewisburg Hall and Warehouse Company Building

6000 NE. Elliott Cir., Corvallis, Benton County, Oregon.

Status **finished**. GERS `3f814b43-1afb-4fa8-bd59-7b9730c7d00e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000804.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000804 — Lewisburg Hall and Warehouse Company Building, Corvallis**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos vernacular 2st drop siding side gable east porch chimney 4/4 sash knee braces
Model: eave 6.2m total 8.8m roof gable, rooted in Overture footprint/GERS 3f814b43-1afb-4fa8-bd59-7b9730c7d00e, features porchlong,chim1.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/91000804.py; models/oregon/by-gers/3f814b43-1afb-4fa8-bd59-7b9730c7d00e/model.gltf + metadata.json; renders render1, render2, render3
