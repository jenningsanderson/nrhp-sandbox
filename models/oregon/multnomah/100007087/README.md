---
nrhp_ref: '100007087'
nrhp_refs_all:
- '100007087'
name: O.K. Jeffery Aircraft Factory
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3300 NE Broadway
gers_id: 74769ac7-bd98-4978-a8a7-43f9d811b15c
status: finished
publishable: true
held_reason: null
lon: -122.63021282222222
lat: 45.534949788888895
eave_height_m: 11.5
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007087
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
source_script: pipeline/manual/100007087.py
model_file: models/oregon/multnomah/models-by-gers/74769ac7-bd98-4978-a8a7-43f9d811b15c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63021282222222
  lat: 45.534949788888895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000004ecd8a4d50a85ec0ea5674907cc4464001987cfd5aa85ec0ea5674907cc4464001987cfd5aa85ec08eaed2dd75c4464020fc7a7459a85ec02959f38876c4464080f3e2c457a85ec0760aa82677c44640b785425f55a85ec0b7df90fc77c446402f1e392d53a85ec06fd16e9978c446404ecd8a4d50a85ec05d7aea4779c446404ecd8a4d50a85ec0ea5674907cc44640
  bbox:
  - -122.6305536
  - 45.534847
  - -122.6299013
  - 45.5350514
  index_anchor_offset_m: 4.67
---

# 100007087 — O.K. Jeffery Aircraft Factory

3300 NE Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `74769ac7-bd98-4978-a8a7-43f9d811b15c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007087.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100007087 — O.K. Jeffery Aircraft Factory, Portland**

Verdict: publishable
Source: Substitute nomination via Oregon SHPO Heritage Data / web copy, labelled in metadata (NPS PDF returned placeholder, not digitized); text read + photos viewed in substitute
Evidence: SUBSTITUTE OR-SHPO: 3st brick/clay-tile wedge industrial flat roof 37in parapet pier extensions, steel multi-light window banks between brick piers, stair tower projects roof, storefront bays; photos Broadway/roof
Model: eave 11.5m total 12.4m, rooted in Overture footprint/GERS 74769ac7-bd98-4978-a8a7-43f9d811b15c (827m2), bespoke script pipeline/manual/100007087.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/100007087.py; models/oregon/by-gers/74769ac7-bd98-4978-a8a7-43f9d811b15c/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: substitute OR-SHPO nomination PDF in cache (Section 7 + photos) + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/100007087.py`: parapet deck cap + stair tower projecting above roof (substitute S7) + pier bands.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
