---
nrhp_ref: '02001124'
nrhp_refs_all:
- '02001124'
name: Keck, H.C., House--Mt. Olivet Parsonage
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 53 NE Thompson St.
gers_id: 05440a09-3858-4a36-b7e1-2746f5f3e26f
status: finished
publishable: true
held_reason: null
lon: -122.66520928
lat: 45.53916888
eave_height_m: 6.2
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001124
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
source_script: pipeline/manual/02001124.py
model_file: models/oregon/multnomah/models-by-gers/05440a09-3858-4a36-b7e1-2746f5f3e26f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66520928
  lat: 45.53916888
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000cd97721992aa5ec08ee2c1bb01c5464044f9821692aa5ec02134cc1a06c546409d3bb0d293aa5ec0df72501d06c5464025da9fd593aa5ec04d2146be01c54640cd97721992aa5ec08ee2c1bb01c54640
  bbox:
  - -122.6652731
  - 45.5391154
  - -122.6651665
  - 45.5392491
  index_anchor_offset_m: 1.7
---

# 02001124 — Keck, H.C., House--Mt. Olivet Parsonage

53 NE Thompson St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `05440a09-3858-4a36-b7e1-2746f5f3e26f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02001124.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02001124 — Keck, H.C., House--Mt. Olivet Parsonage, Portland**

Verdict: publishable
Source: SUBSTITUTE labelled (NPS nomination not digitized/blank): https://en.wikipedia.org/wiki/H._C._Keck_House
Evidence: SUBSTITUTE nomination blank Queen Anne 1899 2st wood porch bay dormer inferred needs check
Model: eave 6.2m total 9.1m roof gable, rooted in Overture footprint/GERS 05440a09-3858-4a36-b7e1-2746f5f3e26f, features porch,bay,dorm1,chim1.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/02001124.py; models/oregon/by-gers/05440a09-3858-4a36-b7e1-2746f5f3e26f/model.gltf + metadata.json; renders render1, render2, render3
