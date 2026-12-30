---
nrhp_ref: '99000604'
nrhp_refs_all:
- '99000604'
name: Leinenweber, Christian, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 3480 Franklin Ave.
gers_id: 4d509f9d-4f09-400f-8f89-d5016ef83659
status: finished
publishable: true
held_reason: null
lon: -123.80478211428571
lat: 46.19166785714286
eave_height_m: 7.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000604.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000604.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000604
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
source_script: pipeline/manual/99000604.py
model_file: models/oregon/clatsop/models-by-gers/4d509f9d-4f09-400f-8f89-d5016ef83659.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.80478211428571
  lat: 46.19166785714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000fa9b508880f35ec000d8ca958b1847408d5253dc82f35ec08388d4b48b184740abde2b0483f35ec02722b2fe85184740be4f55a181f35ec05cab3dec8518474041d24c9c81f35ec0f1506fa1861847409aaa20ab80f35ec03817da9486184740fa9b508880f35ec000d8ca958b184740
  bbox:
  - -123.8048716
  - 46.191587
  - -123.80472
  - 46.1917635
  index_anchor_offset_m: 2.07
---

# 99000604 — Leinenweber, Christian, House

3480 Franklin Ave., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `4d509f9d-4f09-400f-8f89-d5016ef83659`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000604.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000604 — Leinenweber, Christian, House (Astoria)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/99000604-Text.pdf` / `99000604-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Italianate 2st drop siding, shallow hip broad bracketed eaves, south front, full-height bays both ends, segmental-arch upper windows, porch; photos S.

Model: bespoke `pipeline/manual/99000604.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `4d509f9d-4f09-400f-8f89-d5016ef83659` (queue area 202 m2, height 7.28882360458374, floors None, score 75.9). Eave 7.0 m, total 8.6 m, 2 modelled storey(s), roof form `hip`, front compass -90deg. Per-edge opening panels and features (bay2, porch, arch, band) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/99000604.py`; packet `models/oregon/by-gers/4d509f9d-4f09-400f-8f89-d5016ef83659/` (metadata.json + model.gltf only, 133572 bytes, sha256 22caa469b62e62b0...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: full-height end bays and porch missing; both end bays + central porch added.

Regenerated from bespoke `pipeline/manual/99000604.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
