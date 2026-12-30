---
nrhp_ref: '90001512'
nrhp_refs_all:
- '90001512'
name: Neuberger, Isaac, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 630 NW Alpine Ter.
gers_id: da8b5982-f603-4636-9a13-8129c05e5181
status: finished
publishable: true
held_reason: null
lon: -122.7105623
lat: 45.527364
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001512.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001512.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001512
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
source_script: pipeline/manual/90001512.py
model_file: models/oregon/multnomah/models-by-gers/da8b5982-f603-4636-9a13-8129c05e5181.gltf
index: models/oregon/multnomah/index.yaml
---

# 90001512 — Neuberger, Isaac, House

630 NW Alpine Ter., Portland, Multnomah County, Oregon.

Status **finished**. GERS `da8b5982-f603-4636-9a13-8129c05e5181`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001512.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001512 — Neuberger, Isaac, House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/90001512-Text.pdf` / `90001512-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Tudor 2.5st long narrow, brick 1st/half-timber stucco above, side hip-gable+3 gabled projections, west front, bow bay entry, square stair tower, corbelled chimney, garage south in footprint; photos W.

Model: bespoke `pipeline/manual/90001512.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `da8b5982-f603-4636-9a13-8129c05e5181` (queue area 182 m2, height 7.8, floors 2, score 75.7). Eave 6.6 m, total 10.2 m, 2 modelled storey(s), roof form `gable`, front compass 180deg. Per-edge opening panels and features (bayRound, towerSq, chim, garage, dorm2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/90001512.py`; packet `models/oregon/by-gers/da8b5982-f603-4636-9a13-8129c05e5181/` (metadata.json + model.gltf only, 117646 bytes, sha256 1691af164d21dbd9...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: bow bay entry and stair tower weak; projecting bay + arched entry added.

Regenerated from bespoke `pipeline/manual/90001512.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
