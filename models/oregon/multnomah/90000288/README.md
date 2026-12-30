---
nrhp_ref: '90000288'
nrhp_refs_all:
- '90000288'
name: Reed, Rosamond Coursen and Walter R., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2036 SW. Main St.
gers_id: d75459a0-9047-40ce-b76c-5c8e0105b541
status: finished
publishable: true
held_reason: null
lon: -122.6948443
lat: 45.5199582
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000288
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
source_script: pipeline/manual/90000288.py
model_file: models/oregon/multnomah/models-by-gers/d75459a0-9047-40ce-b76c-5c8e0105b541.gltf
index: models/oregon/multnomah/index.yaml
---

# 90000288 — Reed, Rosamond Coursen and Walter R., House

2036 SW. Main St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d75459a0-9047-40ce-b76c-5c8e0105b541`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000288.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000288 — Reed, Rosamond Coursen and Walter R., House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/90000288-Text.pdf` / `90000288-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Queen Anne duplex 2st weatherboard, twin front gables sunburst, steep truncated hip behind, north Main facade, recessed porch battered columns, angled corner bay, shingle bands; photos N.

Model: bespoke `pipeline/manual/90000288.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `d75459a0-9047-40ce-b76c-5c8e0105b541` (queue area 167 m2, height 4.3, floors 2, score 75.1). Eave 7.0 m, total 10.6 m, 2 modelled storey(s), roof form `hipsteep`, front compass 90deg. Per-edge opening panels and features (porch, balcony, bay, dorm2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/90000288.py`; packet `models/oregon/by-gers/d75459a0-9047-40ce-b76c-5c8e0105b541/` (metadata.json + model.gltf only, 88339 bytes, sha256 0a92d8877f216559...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: twin front gables and recessed porch flattened; both front gablets + columned porch added.

Regenerated from bespoke `pipeline/manual/90000288.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
