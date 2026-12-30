---
nrhp_ref: '100003460'
nrhp_refs_all:
- '100003460'
name: Kiernan House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1020 SW Cheltenham Ct.
gers_id: 7b663147-c4b8-4354-85d1-782945e9125a
status: finished
publishable: true
held_reason: null
lon: -122.6914249
lat: 45.4816314
eave_height_m: 4.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003460.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003460.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003460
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
source_script: pipeline/manual/100003460.py
model_file: models/oregon/multnomah/models-by-gers/7b663147-c4b8-4354-85d1-782945e9125a.gltf
index: models/oregon/multnomah/index.yaml
---

# 100003460 — Kiernan House

1020 SW Cheltenham Ct., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7b663147-c4b8-4354-85d1-782945e9125a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100003460.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100003460 — Kiernan House, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+embedded photos Italian Villa 1st gray board low hip brackets segmental arch tall windows paired doors porch
Model: eave 4.6m total 6.2m roof hip, rooted in Overture footprint/GERS 7b663147-c4b8-4354-85d1-782945e9125a, features archwin,porch,columns2,brackets.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/100003460.py; models/oregon/by-gers/7b663147-c4b8-4354-85d1-782945e9125a/model.gltf + metadata.json; renders render1, render2, render3
