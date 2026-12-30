---
nrhp_ref: '91000127'
nrhp_refs_all:
- '91000127'
name: Flanders, Caroline W. and M. Louise, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2421 SW. Arden Rd.
gers_id: d852f40f-de93-4bf6-b7c7-7f86b452fbf9
status: finished
publishable: true
held_reason: null
lon: -122.70266121538461
lat: 45.50486112307692
eave_height_m: 6.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000127.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000127.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000127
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
source_script: pipeline/manual/91000127.py
model_file: models/oregon/multnomah/models-by-gers/d852f40f-de93-4bf6-b7c7-7f86b452fbf9.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70266121538461
  lat: 45.50486112307692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000ec2301b4f7ac5ec0a876e162a0c04640e1021ab6f7ac5ec08929ecfda1c04640bc992c49f9ac5ec04e6d5ff6a1c046404b3d0b42f9ac5ec04fa1a98da0c04640f10813ebf9ac5ec0a8a4f386a0c04640094be1e6f9ac5ec07afeb4519dc04640b01c2103f9ac5ec00fbe8b529dc04640b01c2103f9ac5ec003160a229cc0464087e8c6aaf7ac5ec0510f762f9cc04640f844e8b1f7ac5ec05b83adc89ec04640f387b02bf7ac5ec0d800b6cd9ec04640e766c92df7ac5ec025f4e967a0c04640ec2301b4f7ac5ec0a876e162a0c04640
  bbox:
  - -122.7027538
  - 45.5047648
  - -122.7025861
  - 45.5049436
  index_anchor_offset_m: 1.23
---

# 91000127 — Flanders, Caroline W. and M. Louise, House

2421 SW. Arden Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d852f40f-de93-4bf6-b7c7-7f86b452fbf9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000127.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000127 — Flanders, Caroline W. and M. Louise, House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/91000127-Text.pdf` / `91000127-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: English country 2st cruciform stucco, steep 12/12 cross-gabled shingle roof, east front, 2st gable bay, shed entry cover, massive brick chimney; photos E front.

Model: bespoke `pipeline/manual/91000127.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `d852f40f-de93-4bf6-b7c7-7f86b452fbf9` (queue area 190 m2, height 6.6, floors 2, score 75.3). Eave 6.4 m, total 10.4 m, 2 modelled storey(s), roof form `cross`, front compass 0deg. Per-edge opening panels and features (porch, chim) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/91000127.py`; packet `models/oregon/by-gers/d852f40f-de93-4bf6-b7c7-7f86b452fbf9/` (metadata.json + model.gltf only, 96620 bytes, sha256 6ce1563ddad6e0a5...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: two-storey gable bay flattened; projecting bay + steep front gablet added.

Regenerated from bespoke `pipeline/manual/91000127.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
