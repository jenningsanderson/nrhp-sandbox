---
nrhp_ref: '89000080'
nrhp_refs_all:
- '89000080'
name: Munsell, William O., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1507 SE Alder
gers_id: 163bcab8-5b7a-41a0-9280-554e404e79a6
status: finished
publishable: true
held_reason: null
lon: -122.65037092
lat: 45.5181381
eave_height_m: 4.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000080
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
source_script: pipeline/manual/89000080.py
model_file: models/oregon/multnomah/models-by-gers/163bcab8-5b7a-41a0-9280-554e404e79a6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65037092
  lat: 45.5181381
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000c014d4a6a0a95ec07ce6f6dc53c2464049b3c3a9a0a95ec0e347461850c24640fcab22379ea95ec0fb89141450c24640740d33349ea95ec09428c5d853c24640c014d4a6a0a95ec07ce6f6dc53c24640
  bbox:
  - -122.6504311
  - 45.5180688
  - -122.650281
  - 45.5181843
  index_anchor_offset_m: 1.72
---

# 89000080 — Munsell, William O., House

1507 SE Alder, Portland, Multnomah County, Oregon.

Status **finished**. GERS `163bcab8-5b7a-41a0-9280-554e404e79a6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000080.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000080 — Munsell, William O., House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/89000080-Text.pdf` / `89000080-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Colonial/Craftsman 1.5st square weatherboard, hip roof 4 pedimented gable dormers cardinal, south full porch shed Doric columns, tripartite picture windows, polygonal bay west; photos S/W+S.

Model: bespoke `pipeline/manual/89000080.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `163bcab8-5b7a-41a0-9280-554e404e79a6` (queue area 149 m2, height 10.4, floors 2, score 75.1). Eave 4.2 m, total 8.8 m, 1 modelled storey(s), roof form `hip`, front compass -90deg. Per-edge opening panels and features (porch, dorm4, bay, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/89000080.py`; packet `models/oregon/by-gers/163bcab8-5b7a-41a0-9280-554e404e79a6/` (metadata.json + model.gltf only, 66101 bytes, sha256 24a35fb209393dcd...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: full south porch token-sized; full columned porch + west polygonal bay added.

Regenerated from bespoke `pipeline/manual/89000080.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
