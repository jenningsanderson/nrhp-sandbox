---
nrhp_ref: '80004548'
nrhp_refs_all:
- '80004548'
name: Hyland, Olive and Ellsworth, Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1424 and 1434 SW Morrison, and 716 SW 15th Ave.
gers_id: 68fe6554-5280-4304-b7b5-5e10e7a54a70
status: finished
publishable: true
held_reason: null
lon: -122.6871588
lat: 45.5210891
eave_height_m: 10.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004548.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004548.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004548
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
source_script: pipeline/manual/80004548.py
model_file: models/oregon/multnomah/models-by-gers/68fe6554-5280-4304-b7b5-5e10e7a54a70.gltf
index: models/oregon/multnomah/index.yaml
---

# 80004548 — Hyland, Olive and Ellsworth, Apartments

1424 and 1434 SW Morrison, and 716 SW 15th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `68fe6554-5280-4304-b7b5-5e10e7a54a70`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80004548.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80004548 — Hyland, Olive and Ellsworth, Apartments, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos 1905 three 3st red brick buildings 100x100 lot oriel bays frieze bracketed eaves arch entries flat roof unified footprint walkways lost
Model: eave 10.6m total 11.4m roof flat, rooted in Overture footprint/GERS 68fe6554-5280-4304-b7b5-5e10e7a54a70, features oriels,archdoor,eaveband.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/80004548.py; models/oregon/by-gers/68fe6554-5280-4304-b7b5-5e10e7a54a70/model.gltf + metadata.json; renders render1, render2, render3
