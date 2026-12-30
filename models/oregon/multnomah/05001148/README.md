---
nrhp_ref: 05001148
nrhp_refs_all:
- 05001148
name: Jones Cash Store
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 111 S.E. Belmont St.
gers_id: 96e1baeb-a833-4f92-9b53-e8d83801a362
status: finished
publishable: true
held_reason: null
lon: -122.66446868
lat: 45.51694394
eave_height_m: 11.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001148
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
source_script: pipeline/manual/05001148.py
model_file: models/oregon/multnomah/models-by-gers/96e1baeb-a833-4f92-9b53-e8d83801a362.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66446868
  lat: 45.51694394
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000b6589b1084aa5ec016d8086932c246403c24c67c8aaa5ec010d3197332c24640891d328a8aaa5ec00191346e20c246400452071e84aa5ec09c55fa6420c24640b6589b1084aa5ec016d8086932c24640
  bbox:
  - -122.6647058
  - 45.5166136
  - -122.6643106
  - 45.5171646
  index_anchor_offset_m: 6.8
---

# 05001148 — Jones Cash Store

111 S.E. Belmont St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `96e1baeb-a833-4f92-9b53-e8d83801a362`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001148.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05001148 — Jones Cash Store, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos 1920 Commercial 3st concrete industrial sash grid entry Morrison loading Belmont flat
Model: eave 11.6m total 12.4m roof flat, rooted in Overture footprint/GERS 96e1baeb-a833-4f92-9b53-e8d83801a362, features grid,cornice.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/05001148.py; models/oregon/by-gers/96e1baeb-a833-4f92-9b53-e8d83801a362/model.gltf + metadata.json; renders render1, render2, render3
