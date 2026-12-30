---
nrhp_ref: '81000516'
nrhp_refs_all:
- '81000516'
name: Jacobs-Wilson House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6461 SE Thorburn St.
gers_id: d79fa79b-1d3e-4e8b-8e8d-684acb11f04b
status: finished
publishable: true
held_reason: null
lon: -122.59741477142857
lat: 45.52084872857143
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000516.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000516.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000516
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
source_script: pipeline/manual/81000516.py
model_file: models/oregon/multnomah/models-by-gers/d79fa79b-1d3e-4e8b-8e8d-684acb11f04b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.59741477142857
  lat: 45.52084872857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000e8209edb3aa65ec080684183a8c246401e650e933aa65ec00d3f9358adc24640ac02b5183ca65ec089eaad81adc24640581b63273ca65ec0ba5adda0acc24640c36c5dc53da65ec084ff63d7acc246404b5068fe3da65ec0627da8d9a8c24640e8209edb3aa65ec080684183a8c24640
  bbox:
  - -122.5975338
  - 45.5207676
  - -122.5973251
  - 45.52092
  index_anchor_offset_m: 1.92
---

# 81000516 — Jacobs-Wilson House

6461 SE Thorburn St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d79fa79b-1d3e-4e8b-8e8d-684acb11f04b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000516.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000516 — Jacobs-Wilson House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/81000516-Text.pdf` / `81000516-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Swiss Chalet 2.5st stone foundation/chimneys, broad overhang gable east front, shed dormers N+S, projecting porches, slant bay south, casements; photos W/N.

Model: bespoke `pipeline/manual/81000516.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `d79fa79b-1d3e-4e8b-8e8d-684acb11f04b` (queue area 224 m2, height 10.6, floors 2, score 75.4). Eave 6.2 m, total 9.6 m, 2 modelled storey(s), roof form `gableF`, front compass 0deg. Per-edge opening panels and features (porch, dormLong, chim2, balcony) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/81000516.py`; packet `models/oregon/by-gers/d79fa79b-1d3e-4e8b-8e8d-684acb11f04b/` (metadata.json + model.gltf only, 106884 bytes, sha256 2d4e60cb4fc632e3...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: projecting porches and stone base weak; deep columned porch + stone base band added.

Regenerated from bespoke `pipeline/manual/81000516.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
