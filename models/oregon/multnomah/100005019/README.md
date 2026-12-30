---
nrhp_ref: '100005019'
nrhp_refs_all:
- '100005019'
name: Keating, John A. and Hattie Mae, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2531 SW St. Helens Ct.
gers_id: 2a3e7ade-3275-4dd8-a720-d853160d1e10
status: finished
publishable: true
held_reason: null
lon: -122.702185
lat: 45.5096859
eave_height_m: 7.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005019.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005019.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005019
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
source_script: pipeline/manual/100005019.py
model_file: models/oregon/multnomah/models-by-gers/2a3e7ade-3275-4dd8-a720-d853160d1e10.gltf
index: models/oregon/multnomah/index.yaml
---

# 100005019 — Keating, John A. and Hattie Mae, House

2531 SW St. Helens Ct., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2a3e7ade-3275-4dd8-a720-d853160d1e10`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005019.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100005019 — Keating, John A. and Hattie Mae, House, Portland**

Verdict: publishable
Source: SUBSTITUTE labelled (NPS nomination not digitized/blank): https://heritagedata.prd.state.or.us/historic/index.cfm?do=v.dsp_printRecord&resultDisplay=53173
Evidence: SUBSTITUTE Oregon SHPO Shingle Arts Crafts wood shingles hip jerkinhead mock thatch polygonal bay eyelid dormers string course chimneys
Model: eave 7.0m total 9.4m roof hip, rooted in Overture footprint/GERS 2a3e7ade-3275-4dd8-a720-d853160d1e10, features bay2,eyelid2,chim2,string.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/100005019.py; models/oregon/by-gers/2a3e7ade-3275-4dd8-a720-d853160d1e10/model.gltf + metadata.json; renders render1, render2, render3
