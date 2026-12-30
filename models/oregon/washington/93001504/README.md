---
nrhp_ref: '93001504'
nrhp_refs_all:
- '93001504'
name: Ray, Harold Wass, House
state: oregon
county: Washington
county_slug: washington
city: Hillsboro
address: 5611 NE. Elam Young Pkwy.
gers_id: f048c828-b27c-4cf0-9da4-b60175a6c34c
status: finished
publishable: true
held_reason: null
lon: -122.92194033076923
lat: 45.53062440769231
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001504.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001504.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001504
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
source_script: pipeline/manual/93001504.py
model_file: models/oregon/washington/models-by-gers/f048c828-b27c-4cf0-9da4-b60175a6c34c.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.92194033076923
  lat: 45.53062440769231
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000024d6e25300bb5ec0fe2955a2ecc34640a686ec7200bb5ec0bc90b355eec346409ece15a504bb5ec015dcb4beedc34640b6e2d17c04bb5ec010f7a287ebc34640ec8502b603bb5ec040a951a3ebc34640da311a9e03bb5ec0054f2157eac34640231bfe8900bb5ec0c317dcc5eac346405371885d00bb5ec00cd01154e8c34640483fd0c0feba5ec02a73f38de8c346404268f3eefeba5ec040f10813ebc346401ed72bd1feba5ec028af3a17ebc3464036470cf1feba5ec0e010aad4ecc3464024d6e25300bb5ec0fe2955a2ecc34640
  bbox:
  - -122.9221585
  - 45.5305276
  - -122.9217989
  - 45.5307109
  index_anchor_offset_m: 1.11
---

# 93001504 — Ray, Harold Wass, House

5611 NE. Elam Young Pkwy., Hillsboro, Washington County, Oregon.

Status **finished**. GERS `f048c828-b27c-4cf0-9da4-b60175a6c34c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001504.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001504 — Ray, Harold Wass, House, Hillsboro**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 2st Prairie/Arts&Crafts 30x70ft truncated hip, brick 1st board-batten 2nd horizontal band windows eaves, 1st wings, massive corbelled W chimney smaller E, shed portico N; photo N
Model: eave 6.8m total 9.2m, rooted in Overture footprint/GERS f048c828-b27c-4cf0-9da4-b60175a6c34c (329m2), bespoke script pipeline/manual/93001504.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/93001504.py; models/oregon/by-gers/f048c828-b27c-4cf0-9da4-b60175a6c34c/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/93001504.py`: 1st wing roof slabs at lower height + massive corbelled end chimney + shed entry hood; brick/board-batten band.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
