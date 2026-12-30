---
nrhp_ref: '78002319'
nrhp_refs_all:
- '78002319'
name: Mackenzie, W. R., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1131 SW King Ave.
gers_id: e00cd221-3f29-4bb0-a55f-7594da76076c
status: finished
publishable: true
held_reason: null
lon: -122.69580134285715
lat: 45.520056
eave_height_m: 8.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002319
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
source_script: pipeline/manual/78002319.py
model_file: models/oregon/multnomah/models-by-gers/e00cd221-3f29-4bb0-a55f-7594da76076c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69580134285715
  lat: 45.520056
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000015000000d925aab786ac5ec0679eb70c93c246407a0668b686ac5ec031e1e18794c246408a4ee0e789ac5ec0ae5eea8c94c246401f0eb7e889ac5ec06123ff8293c24640bf1c870b8aac5ec06123ff8293c24640e99b340d8aac5ec00912802491c2464090847d3b89ac5ec07452a92391c246402544543c89ac5ec0874d092d90c246401f11532289ac5ec0874d092d90c24640e970be2289ac5ec075ceaa2a8fc24640a2adef6888ac5ec0e00ed4298fc246406d0d5b6988ac5ec004ff5bc98ec246400e7e874787ac5ec0db7faec78ec24640441e1c4787ac5ec0f850a2258fc246401a434afd86ac5ec0f850a2258fc24640858373fc86ac5ec03f598c1590c24640fd9f68c386ac5ec03f598c1590c2464068e091c286ac5ec09e2d7b6d91c246400920104386ac5ec0096ea46c91c24640a900ce4186ac5ec0d3dee00b93c24640d925aab786ac5ec0679eb70c93c24640
  bbox:
  - -122.695926
  - 45.5199823
  - -122.6956944
  - 45.5201584
  index_anchor_offset_m: 3.58
---

# 78002319 — Mackenzie, W. R., House

1131 SW King Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e00cd221-3f29-4bb0-a55f-7594da76076c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002319.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002319 — Mackenzie, W. R., House, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photo 3st symmetrical low hip central porch balustrade shutters cornice quoins
Model: eave 8.4m total 10.4m roof hip, rooted in Overture footprint/GERS e00cd221-3f29-4bb0-a55f-7594da76076c, features porch,quoins,balustrade.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/78002319.py; models/oregon/by-gers/e00cd221-3f29-4bb0-a55f-7594da76076c/model.gltf + metadata.json; renders render1, render2, render3
