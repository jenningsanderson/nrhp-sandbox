---
nrhp_ref: '87000367'
nrhp_refs_all:
- '87000367'
name: Hole House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 623 Ferry St.
gers_id: 2639b595-d41a-4b7d-b9eb-62b7b8451d71
status: finished
publishable: true
held_reason: null
lon: -123.08168042857143
lat: 45.21773857142857
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000367.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000367.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000367
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000367.py
model_file: models/oregon/yamhill/models-by-gers/2639b595-d41a-4b7d-b9eb-62b7b8451d71.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.08168042857143
  lat: 45.21773857142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000068200193ac55ec0e6b0fb8ee19b46406b2dcc423bc55ec07b2e5393e09b4640fad346753ac55ec0179d2cb5de9b46401d90847d3bc55ec01d8eaed2dd9b464000ab23473ac55ec04e7adff8da9b464078431a1538c55ec0e28fa2cedc9b4640068200193ac55ec0e6b0fb8ee19b4640
  bbox:
  - -123.081756
  - 45.21762
  - -123.081548
  - 45.217821
  index_anchor_offset_m: 2.82
---

# 87000367 — Hole House

623 Ferry St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `2639b595-d41a-4b7d-b9eb-62b7b8451d71`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000367.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000367 — Hole House (Dayton)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Vernacular 1910, irregular 2st 3 bays SE front Ferry, horizontal boards, medium gable boxed eaves returns center hipped, 1/1 sash, L hip porch 5 boxed truncated posts, central door, 37x30ft+18x20 rear addition. Photo front porch/hip-gable

Model: bespoke `pipeline/manual/87000367.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 187 m2, GERS `2639b595-d41a-4b7d-b9eb-62b7b8451d71`).
Eave 6.0 m, total 8.6 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: hip roof scaled 0.88.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/87000367.py`; packet `models/oregon/by-gers/2639b595-d41a-4b7d-b9eb-62b7b8451d71/model.gltf` +
`metadata.json` (95199 bytes, sha256 e1830b9e6a44eef9…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/87000367.py`: L-shaped hip porch on five boxed posts was one slab; added columned front and side porch runs. Regenerated; render3 viewed (render3). Verdict: Publishable.
