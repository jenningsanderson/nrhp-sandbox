---
nrhp_ref: 05001149
nrhp_refs_all:
- 05001149
name: Palestine Lodge
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6401 S. E. Foster Rd.
gers_id: 165084d0-bb49-4162-89fa-7ae534315d45
status: finished
publishable: true
held_reason: null
lon: -122.59669455714285
lat: 45.49009894285714
eave_height_m: 11.5
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001149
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
source_script: pipeline/manual/05001149.py
model_file: models/oregon/multnomah/models-by-gers/165084d0-bb49-4162-89fa-7ae534315d45.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.59669455714285
  lat: 45.49009894285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000007e84ab4d2da65ec04d3162fab9be4640c5611f532da65ec0ce870c50bfbe4640573ac4e432a65ec00f49884dbfbe464027b627ed32a65ec0d69ea39fbabe464087d569ee32a65ec077b00ffcb9be46405ee9c60531a65ec0c54d57c1b9be46407e84ab4d2da65ec04d3162fab9be4640
  bbox:
  - -122.5968586
  - 45.4900438
  - -122.5965151
  - 45.4902134
  index_anchor_offset_m: 4.77
---

# 05001149 — Palestine Lodge

6401 S. E. Foster Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `165084d0-bb49-4162-89fa-7ae534315d45`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001149.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05001149 — Palestine Lodge, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 2st red brick Beaux-Arts/Egyptian Revival 60x90ft flat parapet, W monumental 3st cast-stone arch lattice windows, free-standing Egyptian columns, cast cornice; photo side/front
Model: eave 11.5m total 12.4m, rooted in Overture footprint/GERS 165084d0-bb49-4162-89fa-7ae534315d45 (493m2), bespoke script pipeline/manual/05001149.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/05001149.py; models/oregon/by-gers/165084d0-bb49-4162-89fa-7ae534315d45/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/05001149.py`: parapet deck cap + monumental 3st cast-stone arch + freestanding Egyptian columns.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
