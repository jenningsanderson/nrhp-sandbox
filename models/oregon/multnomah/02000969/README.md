---
nrhp_ref: 02000969
nrhp_refs_all:
- 02000969
name: West Coast Woods Model Home
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 7211 N. Fowler Ave.
gers_id: 0961acc1-17f0-4025-af8d-13e712b21b03
status: finished
publishable: true
held_reason: null
lon: -122.70714272857143
lat: 45.57540425714286
eave_height_m: 5.4
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000969.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000969.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000969
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/02000969.py
model_file: models/oregon/multnomah/models-by-gers/0961acc1-17f0-4025-af8d-13e712b21b03.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70714272857143
  lat: 45.57540425714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000009269238d40ad5ec02fec1ffaa4c9464009cb338a40ad5ec0683ae05fa9c9464049b1edfe42ad5ec026796462a9c94640a8d02f0043ad5ec03fdb0f1da7c94640b467e09142ad5ec03fdb0f1da7c94640dee68d9342ad5ec0ed2aa4fca4c946409269238d40ad5ec02fec1ffaa4c94640
  bbox:
  - -122.7072144
  - 45.5753472
  - -122.7070642
  - 45.5754817
  index_anchor_offset_m: 4.72
---

# 02000969 — West Coast Woods Model Home

7211 N. Fowler Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0961acc1-17f0-4025-af8d-13e712b21b03`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000969.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000969 — West Coast Woods Model Home (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2st English Cottage/Arts&Crafts wood+stone, steep cedar-shake roof central entrance gable to upper roofline, stone half-wall SE, stone+brick chimney, stone porch; photos aerial 1928 + front elevation original

Model: bespoke `pipeline/manual/02000969.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 160 m2, GERS `0961acc1-17f0-4025-af8d-13e712b21b03`).
Eave 5.4 m, total 8.5 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after
per-building fixes (roof form/centering, feature placement, chimney/dormer
seating, band/porch proportions as applicable). Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Separate reviewer follows;
render3/independent review not done by sculptor.


Files: script `pipeline/manual/02000969.py`; packet `models/oregon/by-gers/0961acc1-17f0-4025-af8d-13e712b21b03/model.gltf` +
`metadata.json` (78529 bytes, sha256 9a8c199a53373b90…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: steep cedar-shake roof, central entrance gable and stone chimney read correctly; no geometry change.

Regenerated from bespoke `pipeline/manual/02000969.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
