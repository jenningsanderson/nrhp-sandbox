---
nrhp_ref: '99000642'
nrhp_refs_all:
- '99000642'
name: Leutgert, Henry C., Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2323, 2325, 2327, and 2329 NE Rodney
gers_id: ff40bf61-e4b0-4f43-8df3-e30964a22554
status: finished
publishable: true
held_reason: null
lon: -122.66433026
lat: 45.53982974
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000642.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000642.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000642
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/99000642.py
model_file: models/oregon/multnomah/models-by-gers/ff40bf61-e4b0-4f43-8df3-e30964a22554.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66433026
  lat: 45.53982974
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000002e6123ff82aa5ec0b19014ec1ac54640eb06657586aa5ec02e0e1df11ac546403e05c07886aa5ec09589117816c546404cbfe90283aa5ec0180c097316c546402e6123ff82aa5ec0b19014ec1ac54640
  bbox:
  - -122.6644575
  - 45.5397476
  - -122.6642454
  - 45.5398847
  index_anchor_offset_m: 2.23
---

# 99000642 — Leutgert, Henry C., Building

2323, 2325, 2327, and 2329 NE Rodney, Portland, Multnomah County, Oregon.

Status **finished**. GERS `ff40bf61-e4b0-4f43-8df3-e30964a22554`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000642.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000642 — Leutgert, Henry C., Building (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/99000642-Text.pdf` / `99000642-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Craftsman Foursquare apartments 2st clapboard, hip roof large dormer 4 windows, front porch+balcony boxed columns cross balustrade, 4 doors abreast, paired windows; photos front/side/rear.

Model: bespoke `pipeline/manual/99000642.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `ff40bf61-e4b0-4f43-8df3-e30964a22554` (queue area 250 m2, height 11.1, floors 3, score 75.2). Eave 7.0 m, total 9.6 m, 2 modelled storey(s), roof form `hip`, front compass -90deg. Per-edge opening panels and features (porch2, dormLong, doors4, chim) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/99000642.py`; packet `models/oregon/by-gers/ff40bf61-e4b0-4f43-8df3-e30964a22554/` (metadata.json + model.gltf only, 103801 bytes, sha256 87d2bc34da7c434c...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: front porch/balcony and large dormer weak; two-tier porch/balcony + front gablet dormer added.

Regenerated from bespoke `pipeline/manual/99000642.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
