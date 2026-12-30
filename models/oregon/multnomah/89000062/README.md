---
nrhp_ref: '89000062'
nrhp_refs_all:
- '89000062'
name: Groat--Gates House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 35 NE Twenty-second Ave.
gers_id: 417e6cd9-0e28-48bb-a8fe-e0fd1b6d7c9e
status: finished
publishable: true
held_reason: null
lon: -122.64378814
lat: 45.523450000000004
eave_height_m: 7.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000062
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
source_script: pipeline/manual/89000062.py
model_file: models/oregon/multnomah/models-by-gers/417e6cd9-0e28-48bb-a8fe-e0fd1b6d7c9e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64378814
  lat: 45.523450000000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000006280e95935a95ec0582b24aa01c3464020bf6d5c35a95ec00739398dfec24640db070f8931a95ec0603c8386fec246401cc98a8631a95ec047ee44a401c346406280e95935a95ec0582b24aa01c34640
  bbox:
  - -122.6438819
  - 45.5233925
  - -122.6436478
  - 45.5234883
  index_anchor_offset_m: 2.1
---

# 89000062 — Groat--Gates House

35 NE Twenty-second Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `417e6cd9-0e28-48bb-a8fe-e0fd1b6d7c9e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000062.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000062 — Groat--Gates House (Portland)**

Verdict: publishable (pending separate reviewer)

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/89000062-Text.pdf` / `89000062-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Queen Anne-Eastlake 2.5st shiplap, steep hip +3 pinwheel gables, east front, wrap porch SE, 2st slanted bays, fishscale gables, 2 massive chimneys; photos S+E/E.

Model: bespoke `pipeline/manual/89000062.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `417e6cd9-0e28-48bb-a8fe-e0fd1b6d7c9e` (queue area 193 m2, height 13.6, floors 3, score 75.9). Eave 7.0 m, total 11.2 m, 2 modelled storey(s), roof form `hipsteep`, front compass 0deg. Per-edge opening panels and features (porch, bay, dorm2, chim2, balcony) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/89000062.py`; packet `models/oregon/by-gers/417e6cd9-0e28-48bb-a8fe-e0fd1b6d7c9e/` (metadata.json + model.gltf only, 104076 bytes, sha256 d8d19b031a7e8c24...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: wrap porch and pinwheel gable weak; columned wrap porch + front gablet added.

Regenerated from bespoke `pipeline/manual/89000062.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.
