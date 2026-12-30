---
nrhp_ref: 09001211
nrhp_refs_all:
- 09001211
name: Ladd Carriage House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1331 SW Broadway St.
gers_id: da6c8d29-320c-4a0e-9850-a533b787a396
status: finished
publishable: true
held_reason: null
lon: -122.6823524
lat: 45.5149248
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001211.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001211.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001211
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
source_script: pipeline/manual/09001211.py
model_file: models/oregon/multnomah/models-by-gers/da6c8d29-320c-4a0e-9850-a533b787a396.gltf
index: models/oregon/multnomah/index.yaml
---

# 09001211 — Ladd Carriage House

1331 SW Broadway St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `da6c8d29-320c-4a0e-9850-a533b787a396`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/09001211.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**09001211 — Ladd Carriage House, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+embedded photos Queen Anne Stick carriage 2.5st fishscale steep multiple trussed gables carriage openings arched windows
Model: eave 6.0m total 9.6m roof gable, rooted in Overture footprint/GERS da6c8d29-320c-4a0e-9850-a533b787a396, features trussgable,dorm2,archwin.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/09001211.py; models/oregon/by-gers/da6c8d29-320c-4a0e-9850-a533b787a396/model.gltf + metadata.json; renders render1, render2, render3
