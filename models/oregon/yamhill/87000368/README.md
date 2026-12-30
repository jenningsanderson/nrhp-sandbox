---
nrhp_ref: '87000368'
nrhp_refs_all:
- '87000368'
name: Berry--Sigler Investment Property
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 700 Church St.
gers_id: c922e944-3968-410d-ade4-d0c2c8b27ef6
status: finished
publishable: true
held_reason: null
lon: -123.08333479999999
lat: 45.2185022
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000368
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
source_script: pipeline/manual/87000368.py
model_file: models/oregon/yamhill/models-by-gers/c922e944-3968-410d-ade4-d0c2c8b27ef6.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.08333479999999
  lat: 45.2185022
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000da8cd31055c55ec0e19524cff59b46402387889b53c55ec0280ea0dff79b4640c23060c955c55ec07a008bfcfa9b464062f4dc4257c55ec033880fecf89b4640da8cd31055c55ec0e19524cff59b4640
  bbox:
  - -123.083451
  - 45.218439
  - -123.083228
  - 45.218597
  index_anchor_offset_m: 1.78
---

# 87000368 — Berry--Sigler Investment Property

700 Church St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `c922e944-3968-410d-ade4-d0c2c8b27ef6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000368.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000368 — Berry--Sigler Investment Property (Dayton)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/87000368-Text.pdf` / `87000368-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Bungalow 1st+attic rectangular, gable front with window bank, hip dormer, hip front porch turned Tuscan columns, T&G+shingle siding; photo front+plat.

Model: bespoke `pipeline/manual/87000368.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `c922e944-3968-410d-ade4-d0c2c8b27ef6` (queue area 148 m2, height 4.8207502365112305, floors None, score 75.8). Eave 3.6 m, total 6.4 m, 1 modelled storey(s), roof form `gableF`, front compass 0deg. Per-edge opening panels and features (porch, dorm1, chim) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/87000368.py`; packet `models/oregon/by-gers/c922e944-3968-410d-ade4-d0c2c8b27ef6/` (metadata.json + model.gltf only, 48654 bytes, sha256 aa9ee0be946fca75...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: hip front porch with Tuscan columns token-sized; full columned porch added.

Regenerated from bespoke `pipeline/manual/87000368.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
