---
nrhp_ref: '90000289'
nrhp_refs_all:
- '90000289'
name: Grainger, G. M. and Kate, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 35 Granite St.
gers_id: 0f588827-f579-44b2-8108-1b4166e6d4ae
status: held
publishable: false
held_reason: Footprint 308m2/29.1x17m vs 30x50ft (139m2) main house; merges rear additions/storage/garage
  mass, needs rematch
lon: -122.7173124
lat: 42.1972513
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000289
quality:
  verdict: held
  held_reason: Footprint 308m2/29.1x17m vs 30x50ft (139m2) main house; merges rear additions/storage/garage
    mass, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-merged-additions
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent
    review (footprint mismatch retained; needs rematch).'
sculpt: sculpt.py
source_script: pipeline/manual/90000289.py
model_file: models/oregon/jackson/models-by-gers/0f588827-f579-44b2-8108-1b4166e6d4ae.gltf
index: models/oregon/jackson/index.yaml
---

# 90000289 — Grainger, G. M. and Kate, House

35 Granite St., Ashland, Jackson County, Oregon.

Status **held** — held: Footprint 308m2/29.1x17m vs 30x50ft (139m2) main house; merges rear additions/storage/garage mass, needs rematch. GERS `0f588827-f579-44b2-8108-1b4166e6d4ae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000289.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-additions

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent review (footprint mismatch retained; needs rematch).

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000289 — Grainger, G. M. and Kate, House (Ashland)**

Verdict: held (pending separate reviewer)
Held reason: Footprint 308m2/29.1x17m vs 30x50ft (139m2) main house; merges rear additions/storage/garage mass, needs rematch

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/90000289-Text.pdf` / `90000289-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Eclectic 2st 30x50ft channel siding, steep intersecting hips, 2st turret bay facade, curved wrap veranda south, stickwork frieze, rear additions/garage; photos SE/S.

Model: bespoke `pipeline/manual/90000289.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `0f588827-f579-44b2-8108-1b4166e6d4ae` (queue area 308 m2, height 5.474942207336426, floors None, score 75.6). Eave 6.6 m, total 9.6 m, 2 modelled storey(s), roof form `hipsteep`, front compass 0deg. Per-edge opening panels and features (bayRound, porch, chim) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/90000289.py`; packet `models/oregon/by-gers/0f588827-f579-44b2-8108-1b4166e6d4ae/` (metadata.json + model.gltf only, 126882 bytes, sha256 149f99c13c0451b5...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review (footprint mismatch retained; needs rematch).

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: held: curved wrap veranda and turret bay weak; full columned veranda + projecting bay added, hold retained.

Regenerated from bespoke `pipeline/manual/90000289.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
