---
nrhp_ref: '16000291'
nrhp_refs_all:
- '16000291'
name: James, W. Leland, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5303 SW. Westwood View
gers_id: 4d8e6c37-c35f-4ef8-a2fb-f4985c698ec4
status: finished
publishable: true
held_reason: null
lon: -122.6901882
lat: 45.4847104
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000291.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000291.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000291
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
source_script: pipeline/manual/16000291.py
model_file: models/oregon/multnomah/models-by-gers/4d8e6c37-c35f-4ef8-a2fb-f4985c698ec4.gltf
index: models/oregon/multnomah/index.yaml
---

# 16000291 — James, W. Leland, House

5303 SW. Westwood View, Portland, Multnomah County, Oregon.

Status **finished**. GERS `4d8e6c37-c35f-4ef8-a2fb-f4985c698ec4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/16000291.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**16000291 — James, W. Leland, House, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+embedded photos English Arts Crafts Tudor stucco steep gable hip cedar paired gables dormer 2 massive chimneys casements
Model: eave 5.6m total 8.8m roof hip, rooted in Overture footprint/GERS 4d8e6c37-c35f-4ef8-a2fb-f4985c698ec4, features chim2,gablets2.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/16000291.py; models/oregon/by-gers/4d8e6c37-c35f-4ef8-a2fb-f4985c698ec4/model.gltf + metadata.json; renders render1, render2, render3
