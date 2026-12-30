---
nrhp_ref: '100009051'
nrhp_refs_all:
- '100009051'
name: Pepper, Jim, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 10809 NE Fremont St.
gers_id: a012b6ec-d423-4ce1-ad77-d9dcb724ff0e
status: finished
publishable: true
held_reason: null
lon: -122.55143215714286
lat: 45.548564428571424
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009051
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
source_script: pipeline/manual/100009051.py
model_file: models/oregon/multnomah/models-by-gers/a012b6ec-d423-4ce1-ad77-d9dcb724ff0e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.55143215714286
  lat: 45.548564428571424
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000003a1966b249a35ec00e3d732035c6464087fbc8ad49a35ec0dca62ecf39c646403f0114234ba35ec030a589d239c646406880c1244ba35ec0602f5e3d38c6464092a0aea44ba35ec08aae0b3f38c646401b3f9ea74ba35ec0f7faa42435c646403a1966b249a35ec00e3d732035c64640
  bbox:
  - -122.5514926
  - 45.5484963
  - -122.551372
  - 45.5486396
  index_anchor_offset_m: 2.25
---

# 100009051 — Pepper, Jim, House

10809 NE Fremont St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a012b6ec-d423-4ce1-ad77-d9dcb724ff0e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100009051.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100009051 — Pepper, Jim, House, Portland**

Verdict: publishable
Source: Substitute nomination via Oregon SHPO Heritage Data / web copy, labelled in metadata (NPS PDF returned placeholder, not digitized); text read + photos viewed in substitute
Evidence: SUBSTITUTE OR-SHPO: 1.5st Minimal Traditional cedar shingle L-plan side gable gable-front wing, shed porch posts, rear additions shed dormer, brick chimney; photos S/E porch
Model: eave 4.4m total 7.2m, rooted in Overture footprint/GERS a012b6ec-d423-4ce1-ad77-d9dcb724ff0e (135m2), bespoke script pipeline/manual/100009051.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/100009051.py; models/oregon/by-gers/a012b6ec-d423-4ce1-ad77-d9dcb724ff0e/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: substitute OR-SHPO nomination PDF in cache (Section 7 + photos) + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/100009051.py`: cedar-shingle colour (was mint) + shed porch posts + gable-front wing emphasis.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
