---
nrhp_ref: '89000125'
nrhp_refs_all:
- '89000125'
name: McMorran and Washburne Department Store Building
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 795 Willamette St.
gers_id: ea0ae1f7-8504-496f-8cd2-54112d689036
status: finished
publishable: true
held_reason: null
lon: -123.09245028000001
lat: 44.05119276
eave_height_m: 13.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000125.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000125.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000125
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
source_script: pipeline/manual/89000125.py
model_file: models/oregon/lane/models-by-gers/ea0ae1f7-8504-496f-8cd2-54112d689036.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09245028000001
  lat: 44.05119276
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000063900596edc55ec0a5ae6b6a8f06464045323f92edc55ec0891d328a8a0646407ea83462e6c55ec04257c7968a06464066666666e6c55ec0c8282a768f06464063900596edc55ec0a5ae6b6a8f064640
  bbox:
  - -123.0926261
  - 44.0511029
  - -123.0921865
  - 44.0512531
  index_anchor_offset_m: 3.87
---

# 89000125 — McMorran and Washburne Department Store Building

795 Willamette St., Eugene, Lane County, Oregon.

Status **finished**. GERS `ea0ae1f7-8504-496f-8cd2-54112d689036`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000125.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000125 — McMorran and Washburne Department Store Building, Eugene**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Commercial 4st stucco brick south 7 bays sides 3 belt courses sash parapet storefront
Model: eave 13.6m total 14.6m roof flat, rooted in Overture footprint/GERS ea0ae1f7-8504-496f-8cd2-54112d689036, features belt3,storefront,cornice.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/89000125.py; models/oregon/by-gers/ea0ae1f7-8504-496f-8cd2-54112d689036/model.gltf + metadata.json; renders render1, render2, render3
