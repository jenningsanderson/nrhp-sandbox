---
nrhp_ref: '93000918'
nrhp_refs_all:
- '93000918'
name: Hahn, Henry, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2636 NW. Cornell Rd.
gers_id: c0d80f3c-9d75-4c7e-a219-1e6ee62e497d
status: finished
publishable: true
held_reason: null
lon: -122.7057813
lat: 45.5303301
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000918.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000918.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000918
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
source_script: pipeline/manual/93000918.py
model_file: models/oregon/multnomah/models-by-gers/c0d80f3c-9d75-4c7e-a219-1e6ee62e497d.gltf
index: models/oregon/multnomah/index.yaml
---

# 93000918 — Hahn, Henry, House

2636 NW. Cornell Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c0d80f3c-9d75-4c7e-a219-1e6ee62e497d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000918.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000918 — Hahn, Henry, House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/93000918-Text.pdf` / `93000918-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Arts&Crafts 2.5st brick base/cedar shingle/half-timber gables, hip+gable roofs, east front central hip porch flanked slanted+curved 2st bays, full front porch; photos context+1905 construction NW.

Model: bespoke `pipeline/manual/93000918.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `c0d80f3c-9d75-4c7e-a219-1e6ee62e497d` (queue area 300 m2, height 7.125089168548584, floors 1, score 75.6). Eave 7.0 m, total 11.0 m, 2 modelled storey(s), roof form `cross`, front compass 0deg. Per-edge opening panels and features (bay2, porch, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/93000918.py`; packet `models/oregon/by-gers/c0d80f3c-9d75-4c7e-a219-1e6ee62e497d/` (metadata.json + model.gltf only, 110431 bytes, sha256 e6f897c1dd9bc3c9...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: full front porch and flanking bays missing on short front edge; wide columned porch + central bay added.

Regenerated from bespoke `pipeline/manual/93000918.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
