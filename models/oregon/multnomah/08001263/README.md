---
nrhp_ref: 08001263
nrhp_refs_all:
- 08001263
name: Pacific Hardware and Steel Company Warehouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2181 NW Nicolai St.
gers_id: 571c849d-6fcb-49d7-ac54-b4d8f288d016
status: held
publishable: false
held_reason: HELD footprint 6422m2/137x89m vs S7 103172sqft 4st+basement (~1915m2 footprint); merged adjacent
  non-nominated warehouse/additions
lon: -122.6972922
lat: 45.5417329
eave_height_m: 15.0
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001263
quality:
  verdict: held
  held_reason: HELD footprint 6422m2/137x89m vs S7 103172sqft 4st+basement (~1915m2 footprint); merged
    adjacent non-nominated warehouse/additions
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: HELD footprint 6422m2/137x89m vs S7 103172sqft 4st+basement (~1915m2 footprint);
    merged adjacent non-nominated warehouse/additions
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/08001263.py
model_file: models/oregon/multnomah/models-by-gers/571c849d-6fcb-49d7-ac54-b4d8f288d016.gltf
index: models/oregon/multnomah/index.yaml
---

# 08001263 — Pacific Hardware and Steel Company Warehouse

2181 NW Nicolai St., Portland, Multnomah County, Oregon.

Status **held** — held: HELD footprint 6422m2/137x89m vs S7 103172sqft 4st+basement (~1915m2 footprint); merged adjacent non-nominated warehouse/additions. GERS `571c849d-6fcb-49d7-ac54-b4d8f288d016`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001263.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 6422m2/137x89m vs S7 103172sqft 4st+basement (~1915m2 footprint); merged adjacent non-nominated warehouse/additions

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08001263 — Pacific Hardware and Steel Company Warehouse, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 4st+basement deep red brick warehouse chamfered corner 3st cement entry frame, brick pilasters/quoins, segmental-arch window pairs, parapet belt courses pendants, elevator overruns+chimney; photo SE
Model: eave 15.0m total 16.0m, rooted in Overture footprint/GERS 571c849d-6fcb-49d7-ac54-b4d8f288d016 (6422m2), bespoke script pipeline/manual/08001263.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/08001263.py; models/oregon/by-gers/571c849d-6fcb-49d7-ac54-b4d8f288d016/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/08001263.py`: DEMOTE held: footprint 6422m2/137x89m vs S7 103,172sf 4st+basement (~1915m2 footprint); includes adjacent non-nominated warehouse/additions.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **held** — HELD footprint 6422m2/137x89m vs S7 103172sqft 4st+basement (~1915m2 footprint); merged adjacent non-nominated warehouse/additions (demoted by independent reviewer).
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
