---
nrhp_ref: '91000150'
nrhp_refs_all:
- '91000150'
name: Poole, Otho, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 506 NW. Hermosa Blvd.
gers_id: d2736168-e682-4f39-b78e-b09db95ff0ab
status: finished
publishable: true
held_reason: null
lon: -122.7099056
lat: 45.5255926
eave_height_m: 7.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000150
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
source_script: pipeline/manual/91000150.py
model_file: models/oregon/multnomah/models-by-gers/d2736168-e682-4f39-b78e-b09db95ff0ab.gltf
index: models/oregon/multnomah/index.yaml
---

# 91000150 — Poole, Otho, House

506 NW. Hermosa Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d2736168-e682-4f39-b78e-b09db95ff0ab`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000150.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000150 — Poole, Otho, House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/91000150-Text.pdf` / `91000150-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Spanish Colonial Revival stucco butterfly plan, low hip clay tile, polygonal bays, iron balconies, arched leaded casements, bell tower, NW entry porch twisted columns; photos NW/entry.

Model: bespoke `pipeline/manual/91000150.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `d2736168-e682-4f39-b78e-b09db95ff0ab` (queue area 261 m2, height 9.3, floors 3, score 75.5). Eave 7.2 m, total 10.8 m, 3 modelled storey(s), roof form `hip`, front compass 135deg. Per-edge opening panels and features (towerBell, arch, balcony, porch) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/91000150.py`; packet `models/oregon/by-gers/d2736168-e682-4f39-b78e-b09db95ff0ab/` (metadata.json + model.gltf only, 186237 bytes, sha256 b9330f9cf4d0123b...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: bell tower/campanile barely read; tower shaft raised above roof with tile cap at entry.

Regenerated from bespoke `pipeline/manual/91000150.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
