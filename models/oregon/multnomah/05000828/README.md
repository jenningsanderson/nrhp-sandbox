---
nrhp_ref: 05000828
nrhp_refs_all:
- 05000828
name: Northwest Fence and Wire Works
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 400 NE 11th Ave.
gers_id: c814ab7f-b4e8-415c-96e9-50947375baa5
status: finished
publishable: true
held_reason: null
lon: -122.65426910000001
lat: 45.526014100000005
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000828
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
source_script: pipeline/manual/05000828.py
model_file: models/oregon/multnomah/models-by-gers/c814ab7f-b4e8-415c-96e9-50947375baa5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65426910000001
  lat: 45.526014100000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ad1d20f3dca95ec0f1941f0258c346400f869565e3a95ec0680d391158c34640d3e01170e3a95ec0c08b08104fc3464071789cfddca95ec04913ef004fc34640ad1d20f3dca95ec0f1941f0258c34640
  bbox:
  - -122.6545067
  - 45.5258485
  - -122.6541107
  - 45.5261251
  index_anchor_offset_m: 4.32
---

# 05000828 — Northwest Fence and Wire Works

400 NE 11th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c814ab7f-b4e8-415c-96e9-50947375baa5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000828.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000828 — Northwest Fence and Wire Works, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 2st brick 100x100ft industrial, segmental arches keystones, brick cornice stepped central parapets W/S, sawtooth light monitor, 4.5x5ft multi-light windows paired; photo W/S
Model: eave 8.6m total 9.4m, rooted in Overture footprint/GERS c814ab7f-b4e8-415c-96e9-50947375baa5 (938m2), bespoke script pipeline/manual/05000828.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/05000828.py; models/oregon/by-gers/c814ab7f-b4e8-415c-96e9-50947375baa5/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/05000828.py`: parapet deck cap + sawtooth light monitor raised clear of roof + stepped parapet.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
