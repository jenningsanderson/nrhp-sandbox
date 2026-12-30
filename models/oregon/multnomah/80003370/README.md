---
nrhp_ref: '80003370'
nrhp_refs_all:
- '80003370'
name: Mock, John, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4333 N. Willamette Blvd.
gers_id: a0ca969a-6275-4a7c-9ad5-aaad943fb5bc
status: finished
publishable: true
held_reason: null
lon: -122.71205315714285
lat: 45.57567221428571
eave_height_m: 7.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003370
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
source_script: pipeline/manual/80003370.py
model_file: models/oregon/multnomah/models-by-gers/a0ca969a-6275-4a7c-9ad5-aaad943fb5bc.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.71205315714285
  lat: 45.57567221428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000008602b68391ad5ec0d0be4ddaafc9464027e3738291ad5ec08dddf41db2c94640319cc65194ad5ec004560e2db2c946401f8df96f94ad5ec0b38300cfacc94640625ae55391ad5ec0e90c8cbcacc946402dba505491ad5ec0a63fa0d8afc946408602b68391ad5ec0d0be4ddaafc94640
  bbox:
  - -122.7121849
  - 45.575584
  - -122.7119951
  - 45.57575
  index_anchor_offset_m: 5.2
---

# 80003370 — Mock, John, House

4333 N. Willamette Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a0ca969a-6275-4a7c-9ad5-aaad943fb5bc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003370.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003370 — Mock, John, House, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 2.5st Queen Anne 39.5x54ft clapboard 1st/shingle 2nd cross bellcast gable wood shingles, swept+bellcast front dormers, 2 brick chimneys, full veranda turned posts+balcony; photo S front
Model: eave 7.6m total 11.4m, rooted in Overture footprint/GERS a0ca969a-6275-4a7c-9ad5-aaad943fb5bc (258m2), bespoke script pipeline/manual/80003370.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/80003370.py; models/oregon/by-gers/a0ca969a-6275-4a7c-9ad5-aaad943fb5bc/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/80003370.py`: full front veranda + 2nd-floor balcony, swept dormer emphasis.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
