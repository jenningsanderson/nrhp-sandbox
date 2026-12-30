---
nrhp_ref: '93000024'
nrhp_refs_all:
- '93000024'
name: Olsen and Weygandt Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1421--1441 NE. Broadway
gers_id: f95fb311-fbf9-4d7f-b56b-02d8925fe569
status: finished
publishable: true
held_reason: null
lon: -122.6507429125
lat: 45.535283125
eave_height_m: 5.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000024
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93000024.py
model_file: models/oregon/multnomah/models-by-gers/f95fb311-fbf9-4d7f-b56b-02d8925fe569.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6507429125
  lat: 45.535283125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000d01731a2a3a95ec053cdaca580c44640d61c2098a3a95ec09d1eca0688c4464088aa4ebda4a95ec0f01c250a88c44640f8e92e3fa6a95ec0431b800d88c44640c7287403aaa95ec0d2d5671888c4464056e35b0eaaa95ec0eeab17e87fc4464011a8fe41a4a95ec0e27327d87fc44640d01731a2a3a95ec053cdaca580c44640
  bbox:
  - -122.6510044
  - 45.5351515
  - -122.65061
  - 45.5354033
  index_anchor_offset_m: 5.04
---

# 93000024 — Olsen and Weygandt Building

1421--1441 NE. Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `f95fb311-fbf9-4d7f-b56b-02d8925fe569`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000024.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000024 — Olsen and Weygandt Building, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 1st Spanish Revival tan/orange rug brick, false red-tile roof higher corner bays, cut corner square tower bell-cast pyramidal metal cap, plate-glass bays strip pilasters tile insets; photo Broadway
Model: eave 5.2m total 6.8m, rooted in Overture footprint/GERS f95fb311-fbf9-4d7f-b56b-02d8925fe569 (845m2), bespoke script pipeline/manual/93000024.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/93000024.py; models/oregon/by-gers/f95fb311-fbf9-4d7f-b56b-02d8925fe569/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/93000024.py`: false tile roof cap closing hollow parapet + corner tower cap raised.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
