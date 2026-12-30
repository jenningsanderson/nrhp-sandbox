---
nrhp_ref: '78002321'
nrhp_refs_all:
- '78002321'
name: Postal Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 510 SW 3rd Ave.
gers_id: 2d952b39-1945-4c59-b7d0-dba82a02a2f1
status: finished
publishable: true
held_reason: null
lon: -122.67467495
lat: 45.51931820000001
eave_height_m: 17.0
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002321.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002321.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002321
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
source_script: pipeline/manual/78002321.py
model_file: models/oregon/multnomah/models-by-gers/2d952b39-1945-4c59-b7d0-dba82a02a2f1.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67467495
  lat: 45.51931820000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000be9877e62fab5ec06e9d24027ac24640a5c63a0b31ab5ec053f245d675c24640c065040a2bab5ec07e4f519a72c246405c339ead28ab5ec0cd4301367bc246400cf43faf2eab5ec0a2e6f5717ec24640be9877e62fab5ec06e9d24027ac24640
  bbox:
  - -122.6748684
  - 45.5191224
  - -122.6743578
  - 45.5194838
  index_anchor_offset_m: 5.48
---

# 78002321 — Postal Building

510 SW 3rd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2d952b39-1945-4c59-b7d0-dba82a02a2f1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002321.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002321 — Postal Building, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 4st 100x100ft rust-brown brick off-white terra cotta piers, 20ft bays column/spandrel, flat roof, relieving arches cornice cymatium, light court; photo N/W
Model: eave 17.0m total 18.0m, rooted in Overture footprint/GERS 2d952b39-1945-4c59-b7d0-dba82a02a2f1 (959m2), bespoke script pipeline/manual/78002321.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/78002321.py; models/oregon/by-gers/2d952b39-1945-4c59-b7d0-dba82a02a2f1/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/78002321.py`: parapet deck cap + terra-cotta pier/spandrel bands + cornice.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
