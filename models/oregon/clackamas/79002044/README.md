---
nrhp_ref: '79002044'
nrhp_refs_all:
- '79002044'
name: Milne, James, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 224 Center St.
gers_id: ded9351d-5636-40ee-aac0-65674a997776
status: finished
publishable: true
held_reason: null
lon: -122.60887507777778
lat: 45.35353977777778
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002044.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002044.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002044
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
source_script: pipeline/manual/79002044.py
model_file: models/oregon/clackamas/models-by-gers/ded9351d-5636-40ee-aac0-65674a997776.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.60887507777778
  lat: 45.35353977777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000dbcf189cf7a65ec0749bcb683fad4640118a52e7f6a65ec05c25b3d540ad46404098254bf7a65ec062b4d83741ad464040f7e5ccf6a65ec07938263042ad46405d386b4bf8a65ec0a8b68ab443ad464045ab49a6f9a65ec05049e70d41ad464057ee601ff8a65ec0390d51853fad46400adeebfff7a65ec0bceb6cc83fad4640dbcf189cf7a65ec0749bcb683fad4640
  bbox:
  - -122.6089874
  - 45.3534976
  - -122.6088135
  - 45.3536287
  index_anchor_offset_m: 3.56
---

# 79002044 — Milne, James, House

224 Center St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `ded9351d-5636-40ee-aac0-65674a997776`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002044.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002044 — Milne, James, House, Oregon City**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: Gothic Revival steep gable central gablet lancet casement, central entry porch bracketed deck turned balusters, pedimented architraves, bay/hip porch; photo front
Model: eave 6.2m total 9.6m, rooted in Overture footprint/GERS ded9351d-5636-40ee-aac0-65674a997776 (111m2), bespoke script pipeline/manual/79002044.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/79002044.py; models/oregon/by-gers/ded9351d-5636-40ee-aac0-65674a997776/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/79002044.py`: central gablet lancet + bracketed entry porch (S7/photo).
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
