---
nrhp_ref: '91000057'
nrhp_refs_all:
- '91000057'
name: Olds, Wortman and King Department Store
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 921 SW Morrison St.
gers_id: e450689e-fc19-432a-b051-bea30447c212
status: finished
publishable: true
held_reason: null
lon: -122.68151385000002
lat: 45.520172439999996
eave_height_m: 21.5
total_height_m: 22.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000057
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
source_script: pipeline/manual/91000057.py
model_file: models/oregon/multnomah/models-by-gers/e450689e-fc19-432a-b051-bea30447c212.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68151385000002
  lat: 45.520172439999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000901d0a55a0ab5ec0120df736a2c24640ed41ad0ea5ab5ec04572e8e390c2464041b6d1a5a4ab5ec0514eb4ab90c24640a759a0dda1ab5ec0c9cc052e8fc24640c7accdb59eab5ec05e64027e8dc246408e05854199ab5ec0c5d9be918ac246404da3c9c598ab5ec0d7ba794f8ac24640f07e260c94ab5ec01096b1a19bc24640f36b35359aab5ec085306dee9ec24640901d0a55a0ab5ec0120df736a2c24640
  bbox:
  - -122.6819493
  - 45.5198459
  - -122.6809111
  - 45.5205754
  index_anchor_offset_m: 7.77
---

# 91000057 — Olds, Wortman and King Department Store

921 SW Morrison St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e450689e-fc19-432a-b051-bea30447c212`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000057.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000057 — Olds, Wortman and King Department Store, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 5st steel-frame white terra cotta full block, 9 structural bays, Classical entablature dentil cornice, belt courses, spandrels, large windows; photo corner
Model: eave 21.5m total 22.6m, rooted in Overture footprint/GERS e450689e-fc19-432a-b051-bea30447c212 (3942m2), bespoke script pipeline/manual/91000057.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/91000057.py; models/oregon/by-gers/e450689e-fc19-432a-b051-bea30447c212/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/91000057.py`: parapet deck cap (light-well not roofed over in plan) + entablature/dentil cornice + belt courses.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
