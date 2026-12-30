---
nrhp_ref: '93000449'
nrhp_refs_all:
- '93000449'
name: Marquam Manor
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3211 SW. 10th Ave.
gers_id: 0f329142-50cd-4f42-ae2a-1e3a4d64cd9c
status: finished
publishable: true
held_reason: null
lon: -122.6903457
lat: 45.4995866
eave_height_m: 12.4
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000449.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000449.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000449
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
source_script: pipeline/manual/93000449.py
model_file: models/oregon/multnomah/models-by-gers/0f329142-50cd-4f42-ae2a-1e3a4d64cd9c.gltf
index: models/oregon/multnomah/index.yaml
---

# 93000449 — Marquam Manor

3211 SW. 10th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0f329142-50cd-4f42-ae2a-1e3a4d64cd9c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000449.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000449 — Marquam Manor, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Moderne 4st brick 5 bays pilasters varied parapet pinnacles arch entry Overture height contradicted
Model: eave 12.4m total 13.6m roof flat, rooted in Overture footprint/GERS 0f329142-50cd-4f42-ae2a-1e3a4d64cd9c, features pilasters,pinnacles,archdoor.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/93000449.py; models/oregon/by-gers/0f329142-50cd-4f42-ae2a-1e3a4d64cd9c/model.gltf + metadata.json; renders render1, render2, render3
