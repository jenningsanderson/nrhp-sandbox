---
nrhp_ref: '93001506'
nrhp_refs_all:
- '93001506'
name: Madden--McCaskey House
state: oregon
county: Jackson
county_slug: jackson
city: Central Point
address: 3347 Old Stage Rd.
gers_id: 86041be0-5056-48d0-9f5a-0e5c6c9bd0e5
status: finished
publishable: true
held_reason: null
lon: -122.9499243
lat: 42.3645759
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001506.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001506.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001506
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
source_script: pipeline/manual/93001506.py
model_file: models/oregon/jackson/models-by-gers/86041be0-5056-48d0-9f5a-0e5c6c9bd0e5.gltf
index: models/oregon/jackson/index.yaml
---

# 93001506 — Madden--McCaskey House

3347 Old Stage Rd., Central Point, Jackson County, Oregon.

Status **finished**. GERS `86041be0-5056-48d0-9f5a-0e5c6c9bd0e5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001506.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001506 — Madden--McCaskey House, Central Point**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos palatial bungalow clapboard central gable dormers porte cochere flat porch deck towering chimney
Model: eave 6.4m total 9.8m roof gable, rooted in Overture footprint/GERS 86041be0-5056-48d0-9f5a-0e5c6c9bd0e5, features dorm3,porte,chimtall,flatporch.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/93001506.py; models/oregon/by-gers/86041be0-5056-48d0-9f5a-0e5c6c9bd0e5/model.gltf + metadata.json; renders render1, render2, render3
