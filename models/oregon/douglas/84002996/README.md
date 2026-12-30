---
nrhp_ref: '84002996'
nrhp_refs_all:
- '84002996'
name: Weaver-Worthington Farmstead
state: oregon
county: Douglas
county_slug: douglas
city: Canyonville
address: E of Canyonville
gers_id: 7625e136-dcb3-4e11-be08-8da578415e7c
status: held
publishable: false
held_reason: Footprint 284m2 plain 28x10.1m rectangle, Overture height 1.1m, vs T-plan house+kitchen/addition;
  clearly wrong/merged farm building, needs rematch
lon: -123.2151657
lat: 42.973664
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002996.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002996.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002996
quality:
  verdict: held
  held_reason: Footprint 284m2 plain 28x10.1m rectangle, Overture height 1.1m, vs T-plan house+kitchen/addition;
    clearly wrong/merged farm building, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-wrong-rectangle
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent
    review (footprint mismatch retained; needs rematch).'
sculpt: sculpt.py
source_script: pipeline/manual/84002996.py
model_file: models/oregon/douglas/models-by-gers/7625e136-dcb3-4e11-be08-8da578415e7c.gltf
index: models/oregon/douglas/index.yaml
---

# 84002996 — Weaver-Worthington Farmstead

E of Canyonville, Canyonville, Douglas County, Oregon.

Status **held** — held: Footprint 284m2 plain 28x10.1m rectangle, Overture height 1.1m, vs T-plan house+kitchen/addition; clearly wrong/merged farm building, needs rematch. GERS `7625e136-dcb3-4e11-be08-8da578415e7c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002996.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-wrong-rectangle

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent review (footprint mismatch retained; needs rematch).

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002996 — Weaver-Worthington Farmstead (Canyonville)**

Verdict: held (pending separate reviewer)
Held reason: Footprint 284m2 plain 28x10.1m rectangle, Overture height 1.1m, vs T-plan house+kitchen/addition; clearly wrong/merged farm building, needs rematch

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/84002996-Text.pdf` / `84002996-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Gothic Revival farmhouse 2st T-plan shiplap, five-gabled 12/12 cedar roof, central chimney, south porch+balcony (removed), kitchen+1977 flat addition; photos S 1915/1968.

Model: bespoke `pipeline/manual/84002996.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `7625e136-dcb3-4e11-be08-8da578415e7c` (queue area 284 m2, height 1.142881155014038, floors None, score 75.5). Eave 6.6 m, total 10.2 m, 2 modelled storey(s), roof form `cross`, front compass -90deg. Per-edge opening panels and features (porch, balcony, chim) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/84002996.py`; packet `models/oregon/by-gers/7625e136-dcb3-4e11-be08-8da578415e7c/` (metadata.json + model.gltf only, 109553 bytes, sha256 3b44cd158ea6098c...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review (footprint mismatch retained; needs rematch).

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: held: south porch/balcony absent on merged rectangle; two-tier porch added, wrong-footprint hold retained.

Regenerated from bespoke `pipeline/manual/84002996.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
