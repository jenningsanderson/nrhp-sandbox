---
nrhp_ref: '78002319'
nrhp_refs_all:
- '78002319'
name: Mackenzie, W. R., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1131 SW King Ave.
gers_id: e00cd221-3f29-4bb0-a55f-7594da76076c
status: finished
publishable: true
held_reason: null
lon: -122.6958102
lat: 45.5200878
eave_height_m: 8.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002319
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
source_script: pipeline/manual/78002319.py
model_file: models/oregon/multnomah/models-by-gers/e00cd221-3f29-4bb0-a55f-7594da76076c.gltf
index: models/oregon/multnomah/index.yaml
---

# 78002319 — Mackenzie, W. R., House

1131 SW King Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e00cd221-3f29-4bb0-a55f-7594da76076c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002319.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002319 — Mackenzie, W. R., House, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photo 3st symmetrical low hip central porch balustrade shutters cornice quoins
Model: eave 8.4m total 10.4m roof hip, rooted in Overture footprint/GERS e00cd221-3f29-4bb0-a55f-7594da76076c, features porch,quoins,balustrade.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/78002319.py; models/oregon/by-gers/e00cd221-3f29-4bb0-a55f-7594da76076c/model.gltf + metadata.json; renders render1, render2, render3
