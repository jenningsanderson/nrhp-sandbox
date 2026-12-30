---
nrhp_ref: '14000598'
nrhp_refs_all:
- '14000598'
name: Honeyman, Walter B. & Myrtle E., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2658 NW. Cornell Rd.
gers_id: 196edbb9-e48b-46ab-836f-da80b4bd6f94
status: finished
publishable: true
held_reason: null
lon: -122.7063472
lat: 45.5308218
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000598.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000598.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000598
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
source_script: pipeline/manual/14000598.py
model_file: models/oregon/multnomah/models-by-gers/196edbb9-e48b-46ab-836f-da80b4bd6f94.gltf
index: models/oregon/multnomah/index.yaml
---

# 14000598 — Honeyman, Walter B. & Myrtle E., House

2658 NW. Cornell Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `196edbb9-e48b-46ab-836f-da80b4bd6f94`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000598.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**14000598 — Honeyman, Walter B. & Myrtle E., House, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+embedded photos Tudor 2.5st 3-bay clapboard ground false half-timber upper jerkinhead 3 front dormers entry portico corbelled chimney multipane
Model: eave 6.4m total 9.6m roof hip, rooted in Overture footprint/GERS 196edbb9-e48b-46ab-836f-da80b4bd6f94, features dorm3,portico,chim1,halftimber.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/14000598.py; models/oregon/by-gers/196edbb9-e48b-46ab-836f-da80b4bd6f94/model.gltf + metadata.json; renders render1, render2, render3
